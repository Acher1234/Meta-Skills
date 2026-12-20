# video-transcription — Install

Python side (once, in the shared venv):

```bash
cd ~/.meta-skills/skills/media/video-transcription
~/.meta-skills/install.sh pip init .
```

`requirements.txt` installs `faster-whisper` (ctranslate2 wheel — works on
ARM64), `youtube-transcript-api` and `yt-dlp`. The CLI calls `yt-dlp` as
`python -m yt_dlp`, so no separate binary is needed.

System tools: **ffmpeg** (`ffmpeg -version`; apt: `apt-get install -y ffmpeg`).

## Optional — yt-dlp HD / YouTube challenges (Node + PO token)

Audio-only downloads usually work without this. If yt-dlp answers `403` or
`Sign in to confirm you're not a bot`, give it a JS runtime (Node) and, for
1080p video, a PO-token provider. Two `.env` settings pass them through:

- `YTDLP_JS_RUNTIME=/root/.hermes/node/bin/node` — adds
  `--js-runtimes node:<path> --remote-components ejs:github`.
- `YTDLP_POT_BASE_URL=http://127.0.0.1:4416` — adds
  `--extractor-args youtubepot-bgutilhttp:base_url=<url>`.

The provider (bgutil, Node server on port 4416) and the full recipe are in
[`references/yt-dlp.md`](references/yt-dlp.md) — read it before chasing
"only 360p" or `HTTP Error 403`.

## Whisper models

faster-whisper downloads the model on first use from Hugging Face
(`base` ~145 MB, `small` ~460 MB). On an offline box, copy the model cache
(`~/.cache/huggingface/hub/models--Systran--faster-whisper-*`) from another
machine, or drop a local CTranslate2 model directory and pass
`--model /path/to/model`.
