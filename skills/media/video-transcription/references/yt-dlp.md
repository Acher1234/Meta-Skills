# yt-dlp — runtime, 403, HD, batches

`cli.py` calls `python -m yt_dlp` (venv) with the flags below from `.env`:

| `.env` key | yt-dlp flags added |
|---|---|
| `YTDLP_JS_RUNTIME=/path/to/node` | `--js-runtimes node:<path> --remote-components ejs:github` |
| `YTDLP_POT_BASE_URL=http://127.0.0.1:4416` | `--extractor-args youtubepot-bgutilhttp:base_url=http://127.0.0.1:4416` |
| `YTDLP_EXTRA_ARGS=--cookies-from-browser firefox` | appended verbatim |

Audio-only (`bestaudio/best`) usually works without any of this. Add the two
optional blocks when YouTube answers `403 Forbidden`,
`Sign in to confirm you're not a bot`, or when you also need 1080p video.

## 1. Why YouTube caps at 360p — and how to lift it

`yt-dlp -F` showing only storyboards and format `18` (360p) is **not** a block
of the machine or the account: YouTube wants a **PO token** for DASH URLs.

- **PO-token provider** (bgutil, local, once):
  ```bash
  git clone --depth 1 https://github.com/Brainicism/bgutil-ytdlp-pot-provider.git ~/.hermes/tools/bgutil-pot
  cd ~/.hermes/tools/bgutil-pot/server && npm ci && npx tsc      # → build/main.js
  node build/main.js --port 4416 &                               # long-running
  curl -s http://127.0.0.1:4416/ping                              # {"version":"2.0.2"}
  ```
  Server must be running **before** the yt-dlp call; if it dies you silently
  fall back to 360p.
- **JS challenge (`n` challenge)**: even with the PO token, the download falls
  back to format `18` unless `--remote-components ejs:github` is passed (cached
  after the first fetch).
- **Never force `player_client`** while the provider runs (`android_vr` needs a
  GVS token, `tv` reloads, `web` gives SABR images) — leave the defaults.
- **Verify the result, not the format list**: `ffprobe -show_entries
  stream=width,height -of csv=p=0 out.mp4` → `1080,1920` is OK, `360,640` means
  one of the two locks fell back on the command that downloaded.
- Format selector: `137+bestaudio/136+bestaudio/best[height<=1080]/18` — never
  hardcode audio id `140` (Shorts have opus `251`, so `137+140` fails silently
  to `18`).
- `--download-sections` on a long DASH stream exits `ffmpeg exited with code 1`
  — unrelated to the token; probe with `-F` instead.

Without a Node runtime and provider, the pragmatic path for this skill is
audio-only: transcription doesn't need 1080p.

## 2. Other failures

- **403 on one video in a batch** — transient: retry that single video.
- **Batch throttling** — around the ~100th video YouTube starts failing every
  URL in ~4 s while manual calls succeed. Not a token/release problem:
  - retry loop per video with waits `(0, 20, 60)` s, `time.sleep(2)` between
    successful downloads, log `stderr[-120:]` on failure;
  - `--download-archive archive.txt` (or skip outputs already on disk, > 50 kB)
    so a re-run resumes instead of redoing everything.
- **Subtitle 429** — see
  [`youtube-captions.md`](youtube-captions.md) (wait 45–60 s, re-run same cmd).
- **List of videos** (channel, playlist): enumerate with
  `--flat-playlist --print "%(id)s|%(duration)s|%(title)s"` — the Shorts tab
  returns newest first, `reverse()` for chronological numbering.
- **Temp lists**: `~/.hermes/cache/scratch` is purged after 24 h — keep any
  list file next to the output, not in scratch.
- **Range**: yt-dlp supports 1000+ sites (YouTube, TikTok, Instagram, Facebook,
  X, Vimeo…); the captions tier only exists for YouTube, everything else goes
  straight to audio + whisper.
