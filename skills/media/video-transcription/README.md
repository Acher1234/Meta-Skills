# video-transcription

Transcribe a video or audio file to text: cheap captions first (YouTube
transcript API, then `yt-dlp` subtitles) and a local `faster-whisper` fallback
for captionless media — reels, voice notes, screen recordings, or videos whose
captions are disabled.

- [`SKILL.md`](SKILL.md) — command index (the registered slice is only the
  `### TO COPY` block + a pointer back here).
- [`install.md`](install.md) — ffmpeg, `pip init` (faster-whisper, yt-dlp,
  youtube-transcript-api), optional yt-dlp Node/PO-token runtime.
- References: [`youtube-captions.md`](references/youtube-captions.md),
  [`whisper.md`](references/whisper.md),
  [`yt-dlp.md`](references/yt-dlp.md).

Quick start:

```bash
export CURRENT_SKILL_DIRECTORY=~/.hermes/skills/video-transcription
cd ~/.meta-skills/skills/media/video-transcription
~/.meta-skills/.venv/bin/python scripts/cli.py run "https://youtu.be/<id>"
```
