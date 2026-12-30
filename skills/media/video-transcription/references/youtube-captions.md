# Captions tier — cheap first

`clic.py captions <url>` tries, in order:

1. **youtube-transcript-api** (`YouTubeTranscriptApi().fetch(video_id, languages=[…])`,
   or the legacy `get_transcript()`) — ~2 s, no download.
2. **yt-dlp subtitles** — `--skip-download --write-subs --write-auto-subs
   --sub-langs "fr.*,fr,en.*,en" --sub-format vtt` — covers manual + auto
   captions and any platform.
3. Only if both return nothing: run the audio → whisper path.

For a video that *has* captions, never call whisper: the captions are free and
usually better.

## Pick the right language up front

- Aim for the target language (`--lang fr` → `fr.*,fr`) — one round-trip.
- Without `--lang`, `CAPTION_LANGS` in `.env` (`fr.*,fr,en.*,en`) is used in
  order.
- Auto-captions are the channel's spoken language; ask for `en` on an English
  video even if you only read French.

## Auto-captions are rolling — de-duplicate them

YouTube's auto-caption VTT repeats almost every word: both the *growth* form
(cue n+1 = cue n + new words) and the *sliding-window* form (two growing lines
per cue). Naively joining the cues gives a text where every sentence appears
2–3 times.

`cli.py` reparses the VTT and keeps only the new words of each cue: for every
cue, find the longest suffix of the words already kept that equals a prefix of
the new cue, and append the rest. (`dedupe_rows()` in `scripts/cli.py`.)
Result: a transcript that reads through once, with no duplicated lines.

## Known failures and fixes

- **`HTTP Error 429: Too Many Requests` on `--write-auto-subs`** — YouTube rate
  limits chained calls. Wait 45–60 s and run the **same** command again: it
  works. Also check the `.vtt` already on disk: a "partial" file is often
  complete — look at its size before concluding it failed.
- **`TranscriptsDisabled` / `NoTranscriptFound`** — the video really has no
  caption track: fall through to whisper.
- **IP blocked (cloud IP, Data Centre)** — the transcript API answers with an
  IP/429 error; from a residential connection it works. Set `YOUTUBE_PROXY`
  (any http/socks5h proxy, e.g. an `ssh -D` tunnel to a home machine): both
  tiers and the whisper download go through it. Without one, run from another host.
- **`yt-dlp` returns 403 or only 360p** — see
  [`yt-dlp.md`](yt-dlp.md) (JS runtime + PO token provider). Captions are not
  affected by the HD locks; audio-only usually downloads without them.
- **Shortcut**: after a failing call, the API's error names the exact reason;
  `cli.py captions` prints it in `errors` and the exit payload stays JSON.

## Output contract

`transcript.txt` = `[H:MM:SS] text` lines (timestamps useful for chapters),
`transcript.vtt` + `transcript.srt` = the cleaned cues, `metadata.json` =
`source` (`captions-api` | `captions-ytdlp`), `language`, `segments`, `written`.
