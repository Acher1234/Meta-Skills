# Whisper tier — local, via faster-whisper

Used only when the captions tier found nothing (captionless video, reel, voice
note, screen recording) or with `--force-whisper`.

## Pipeline

```
-media file or URL─→ 16 kHz mono WAV ─→ faster-whisper ─→ [H:MM:SS] txt + vtt + srt
```

`cli.py audio <url>` does the download + `ffmpeg -vn -ac 1 -ar 16000`.
WhatsApp voice notes arrive as `.ogg` under
`~/.hermes/cache/documents/native-inputs/<hash>/aud_*.ogg` — feed the `.ogg`
straight to `cli.py transcribe` (ffmpeg reads ogg); no need to re-download.

## Model choice

| model  | use when | speed on the Orange Pi (CPU, int8) |
|--------|----------|------------------------------------|
| `base` | gist, quick summary | ≈ 0.4–0.5× realtime (90 s audio ≈ 3 min; 25 min video ≈ 10–15 min) |
| `small`| names, products, companies, people | ≈ 0.25× realtime (2 min audio ≈ 6–8 min) |
| `medium` / `large-v3` | rare; needs a GPU to be sane | — |

- `base` **mangles proper nouns** and technical vocabulary (Salesforce →
  « celles forces »). When the content names products or people, use `small`
  **and** an `--prompt` carrying the expected vocabulary:
  `--model small --prompt "Discussion technique : Salesforce, Gmail, skills, .env"`.
- Never announce an ETA from the model name — size it from a measured run.
- Device: `WHISPER_DEVICE=auto` picks `cuda` when CTranslate2 sees a GPU, else
  `cpu` with `compute_type=int8` (GPU: `float16`).

## Pitfalls

- **A full-file pass prints nothing until it finishes.** The generator yields
  segments one by one; `cli.py` writes `transcript.txt` **incrementally** and
  logs every 25 segments. The file growing on disk is the real progress signal
  — do not kill a silent run that is still writing.
- **Whisper drops the first ~10 s** on a long pass. When the opening matters,
  cut a head slice first: `ffmpeg -i in.mp4 -t 15 -y head.wav`, transcribe it
  separately, then prepend.
- **Language**: pass `--language fr` (or `WHISPER_LANGUAGE`) when known — auto
  detection is slower and mis-fires on music-only audio. Without it, the
  detected language is reported in the JSON and in `metadata.json`.
- **Music/noise only** → empty segments: check `--language`, then report the
  audio has no speech rather than returning an empty transcript.
- **Long jobs** → `background=true` + `notify_on_complete=true` (or
  `process_manage wait`); `transcript.txt` appears as soon as the first segment
  is written.
- **Install**: `~/.meta-skills/install.sh pip init .` installs `faster-whisper`
  (ctranslate2 wheel, works on ARM64) — do not pull `openai-whisper` + torch on
  an ARM box. First run downloads the model from Hugging Face
  (`WHISPER_MODEL=/path/to/ct2-model` for an offline copy).
- **faster-whisper settings used**: `vad_filter=True` (skips silences),
  `beam_size=1` for `tiny`/`base`, `5` otherwise, `initial_prompt` = `--prompt`.

## Alternatives (documented, not wired)

- **whisper.cpp** — no Python, GGUF quantised, good for macOS/edge/Windows
  without a Python venv. Use it when faster-whisper can't install.
- **WhisperX** — word-level timestamps + speaker diarisation (pyannote). GPU
  territory; out of scope here (no diarization in this CLI).
- **youtube-transcript-api** is the right tool when captions exist — see
  [`youtube-captions.md`](youtube-captions.md).

## Output

`<OUTPUT_DIR>/<id>/transcript.txt` (timestamped), `.vtt`, `.srt`,
`metadata.json` (`source: "whisper"`, `model`, `language`,
`language_probability`, `duration`, `segments`). Feed the transcript to the
normal summarisation path; delete the downloaded audio (`<id>/audio.*`) unless
the user asked to keep it.
