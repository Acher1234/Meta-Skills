# Origin

First-party skill — built for Meta-Skills from the Hermes `video-transcription`
skill plus a survey of public agent skills (June–December 2026). No upstream
tree is vendored; the value is the *two-tier* design (captions first, whisper
fallback) with the field-tested pitfalls from running it on an ARM64 host.

## What was taken from where

- **Hermes `video-transcription`** (own notes): whisper pitfalls — model choice
  (`base` vs `small` + `initial_prompt`), VAD, first-10s drop, incremental
  writing, measured throughput on the Orange Pi, WhatsApp `.ogg` voice notes,
  yt-dlp YouTube 403 / HD / PO-token recipe and batch throttling.
- **MagnusTautra/youtube-transcribe-skill** (MIT) — the two-tier strategy
  (YouTube captions API first, whisper fallback) and the per-video output
  folder `transcripts/<video-id>/` with `transcript.txt`, `.vtt`,
  `metadata.json`.
- **iamvista/video-notes** (MIT) — zero-pip stdlib style; clean de-duplication
  of YouTube's rolling auto-captions (growth and sliding-window overlap
  formats) by longest suffix/prefix overlap.
- **tvr-ux/claude-transcribe-skill** (MIT) — platform-agnostic `yt-dlp` download
  (1000+ sites), 16 kHz mono WAV conversion, whisper model/language flags.
- **Comparison reading** (faster-whisper vs whisper.cpp vs WhisperX, 2026):
  faster-whisper is the right CPU/ARM choice; whisper.cpp noted in
  `references/whisper.md` as the no-Python alternative; WhisperX for word
  timestamps + diarization on GPU (out of scope here).
- **jdepoix/youtube-transcript-api** — the captions tier API
  (`fetch()` → snippets; older `get_transcript()` supported).
- **ZeroPointRepo/youtube-skills** — reviewed, not used: it proxies a paid
  third-party API (TranscriptAPI). Offline/local is the point of this skill.

## Deliberately not included

- No hosted API tier (no key, no quota).
- No word-level alignment / speaker diarization (WhisperX, GPU-only).
- No summarisation — the transcript goes back to the agent's normal
  summarisation path (e.g. the `youtube-content` skill).
