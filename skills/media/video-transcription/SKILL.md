---
name: video-transcription
description: >-
  Transcribe a video or audio file to text — captions first (YouTube transcript
  API, then yt-dlp subtitles), local faster-whisper fallback for captionless
  media. Use when the user asks to transcribe or summarize a video, a reel or
  a voice note, or invokes /video-transcription_*.
disable-model-invocation: true
---

### TO COPY

# video-transcription

Per-workspace registration slice. Optional settings live in `{SKILL_PATH}/.env`
(`.env.example`: whisper model, language, output dir, yt-dlp runtime, YouTube proxy).

## Working directory

Placeholders changed by `/meta-skills` at copy time (NAME => {PLACEHOLDER}):

IS_GLOBAL => {IS_GLOBAL}
TYPE_OF_AI_TOOLS => {TYPE_OF_AI_TOOLS}
SKILL_PATH => {SKILL_PATH}

Bash / zsh:

```bash
export CURRENT_SKILL_DIRECTORY="{SKILL_PATH}"
```

PowerShell (Windows):

```powershell
$env:CURRENT_SKILL_DIRECTORY = "{SKILL_PATH}"
```

##### END TO COPY

# video-transcription

## When to use

Captionless media — reels, voice notes, screen recordings, YouTube videos with
captions disabled — or when the transcript API returns empty/errors. For a
YouTube video *with* captions, the cheap `captions` tier is enough (no whisper).

## Slash commands

Run from the library: `~/.meta-skills/skills/media/video-transcription/`
with `~/.meta-skills/.venv/bin/python scripts/cli.py …` — JSON on stdout,
logs on stderr.

| Slash | CLI | Description |
|-------|-----|-------------|
| `/video-transcription_run` | `cli.py run <url>` | Two-tier: captions first, whisper fallback |
| `/video-transcription_captions` | `cli.py captions <url> [--lang fr]` | Captions only (API → yt-dlp subs, de-duplicated) |
| `/video-transcription_audio` | `cli.py audio <url>` | Audio → 16 kHz mono WAV |
| `/video-transcription_transcribe` | `cli.py transcribe <file>` | faster-whisper on any local media |
| `/video-transcription_info` | `cli.py info <url>` | Title, duration, chapters, caption languages |

## How to run

1. `export CURRENT_SKILL_DIRECTORY=<registered skill dir>` (where `.env` lives).
2. Install once: [`install.md`](install.md) — `./install.sh pip init .` + ffmpeg.
3. Prefer `run`: captions tier ~2 s; whisper only when no captions (or `--force-whisper`).
4. Output: `<OUTPUT_DIR>/<id>/transcript.{txt,vtt,srt}` + `metadata.json`.

## Rules

- Captions first. Whisper only when no captions or `--force-whisper`.
- `--model base` for gist; `--model small` when names/products matter, with
  `--prompt` carrying the expected vocabulary.
- Pass `--language fr|en|he` when known (`WHISPER_LANGUAGE` in `.env`).
- Long jobs: `background=true` + `notify_on_complete=true`; files are written
  incrementally. Never promise an ETA from the model name.
- Details: [`references/youtube-captions.md`](references/youtube-captions.md),
  [`references/whisper.md`](references/whisper.md),
  [`references/yt-dlp.md`](references/yt-dlp.md).
