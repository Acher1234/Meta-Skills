#!/usr/bin/env python3
"""video-transcription CLI — captions first, local faster-whisper fallback.

Subcommands (JSON on stdout, logs on stderr):
  info        metadata + caption languages of a URL
  captions    captions only: YouTube transcript API, then yt-dlp subtitles
  audio       download the audio track and convert to 16 kHz mono WAV
  transcribe  faster-whisper on a local media file
  run         two-tier: captions first, whisper only when captions are missing
"""

from __future__ import annotations

import argparse
import html
import json
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

_SCRIPTS = Path(__file__).resolve().parent
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from skill_env import ENV  # noqa: E402

YOUTUBE_RE = re.compile(
    r"(?:youtu\.be/|youtube\.com/(?:watch\?(?:.*&)?v=|shorts/|live/|embed/|v/))"
    r"([A-Za-z0-9_-]{11})"
)
TS_RE = re.compile(r"(\d{2}):(\d{2}):(\d{2})[.,](\d{3})\s+-->")


def log(msg: str) -> None:
    print(msg, file=sys.stderr, flush=True)


def emit(payload: dict) -> None:
    print(json.dumps(payload, ensure_ascii=False))


def youtube_id(url: str) -> str | None:
    m = YOUTUBE_RE.search(url)
    return m.group(1) if m else None


def fmt_clock(sec: float) -> str:
    sec = max(0.0, float(sec))
    h = int(sec // 3600)
    m = int(sec % 3600 // 60)
    s = int(sec % 60)
    return f"{h:d}:{m:02d}:{s:02d}"


def fmt_srt_ts(sec: float) -> str:
    sec = max(0.0, float(sec))
    ms = int(round(sec * 1000))
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def fmt_vtt_ts(sec: float) -> str:
    return fmt_srt_ts(sec).replace(",", ".")


# --------------------------------------------------------------------------
# subtitles: parse, de-duplicate, write
# --------------------------------------------------------------------------
def parse_subtitle_file(path: Path) -> list[tuple[float, str]]:
    """Parse a .vtt (or .srt) file into (start_seconds, text) rows."""
    text = path.read_text(encoding="utf-8", errors="ignore")
    rows: list[tuple[float, str]] = []
    start = 0.0
    for block in re.split(r"\n\s*\n", text):
        for line in (ln.strip() for ln in block.splitlines() if ln.strip()):
            m = TS_RE.match(line)
            if m:
                h, mi, s, ms = (int(x) for x in m.groups())
                start = h * 3600 + mi * 60 + s + ms / 1000
                continue
            if line.isdigit() or line.upper().startswith(("WEBVTT", "NOTE", "KIND", "LANGUAGE")):
                continue
            clean = re.sub(r"<[^>]+>", "", line)
            clean = html.unescape(clean).strip()
            if clean:
                rows.append((start, clean))
    return rows


def dedupe_rows(rows: list[tuple[float, str]]) -> list[tuple[float, str]]:
    """Collapse YouTube's rolling auto-captions (growth and sliding-window).

    Each new cue usually repeats the words of the previous cue and adds a few.
    Keep only the new words, using the longest suffix/prefix word overlap.
    """
    acc: list[str] = []
    out: list[tuple[float, str]] = []
    for start, text in rows:
        words = text.split()
        if not words:
            continue
        overlap = 0
        for n in range(min(len(acc), len(words)), 0, -1):
            if acc[-n:] == words[:n]:
                overlap = n
                break
        new = words[overlap:]
        if not new:
            continue
        acc.extend(new)
        out.append((start, " ".join(new)))
    return out


def write_outputs(folder: Path, segments: list[dict], meta: dict) -> dict[str, str]:
    """Write transcript.txt, .vtt, .srt and metadata.json; return their paths."""
    folder.mkdir(parents=True, exist_ok=True)
    txt = folder / "transcript.txt"
    vtt = folder / "transcript.vtt"
    srt = folder / "transcript.srt"
    with txt.open("w", encoding="utf-8") as f:
        for seg in segments:
            f.write(f"[{fmt_clock(seg['start'])}] {seg['text'].strip()}\n")
    with vtt.open("w", encoding="utf-8") as f:
        f.write("WEBVTT\n\n")
        for i, seg in enumerate(segments, 1):
            end = seg.get("end") or seg["start"] + 2
            f.write(f"{i}\n{fmt_vtt_ts(seg['start'])} --> {fmt_vtt_ts(end)}\n{seg['text'].strip()}\n\n")
    with srt.open("w", encoding="utf-8") as f:
        for i, seg in enumerate(segments, 1):
            end = seg.get("end") or seg["start"] + 2
            f.write(f"{i}\n{fmt_srt_ts(seg['start'])} --> {fmt_srt_ts(end)}\n{seg['text'].strip()}\n\n")
    meta = {**meta, "segments": len(segments), "written": datetime.now(timezone.utc).isoformat()}
    (folder / "metadata.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    return {"dir": str(folder), "txt": str(txt), "vtt": str(vtt), "srt": str(srt),
            "metadata": str(folder / "metadata.json")}


# --------------------------------------------------------------------------
# yt-dlp helpers
# --------------------------------------------------------------------------
def yt_dlp_run(args: list[str], *, timeout: int | None = None) -> subprocess.CompletedProcess:
    cmd = [sys.executable, "-m", "yt_dlp", "--no-progress", "--no-playlist", *ENV.ytdlp_extra_args(), *args]
    return subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)


def probe(url: str) -> dict:
    r = yt_dlp_run(["-J", "--skip-download", url], timeout=120)
    if r.returncode != 0:
        return {"ok": False, "error": (r.stderr or r.stdout).strip()[-400:]}
    data = json.loads(r.stdout)
    manual = {str(k).split("-")[0] for k in (data.get("subtitles") or {})}
    auto = {str(k).split("-")[0] for k in (data.get("automatic_captions") or {})}
    preferred = [x for x in ("fr", "en", "he", "iw", "es", "de", "ar") if x in manual or x in auto]
    return {
        "ok": True,
        "id": data.get("id"),
        "title": data.get("title"),
        "channel": data.get("channel") or data.get("uploader"),
        "duration": data.get("duration"),
        "upload_date": data.get("upload_date"),
        "is_youtube": "youtube" in (data.get("webpage_url_domain") or ""),
        "manual_captions": len(manual),
        "auto_captions": len(auto),
        "caption_langs": preferred,
    }


def lang_list(lang: str | None) -> list[str]:
    """Caption languages to request, best first."""
    base = [x for x in ENV.caption_langs().split(",") if x]
    if not lang:
        return base
    return [f"{lang}.*", lang, *[x for x in base if x.split(".")[0] != lang]]


def _snippet_pair(snippet) -> tuple[float, str]:
    """Normalise a youtube-transcript-api snippet (dataclass or dict)."""
    if isinstance(snippet, dict):
        return float(snippet.get("start", 0)), str(snippet.get("text", ""))
    return float(getattr(snippet, "start", 0)), str(getattr(snippet, "text", ""))


def api_captions(video_id: str, lang: str | None) -> tuple[list[tuple[float, str]], str, str | None]:
    """Tier 1 — youtube-transcript-api. Returns (rows, language, error)."""
    try:
        import youtube_transcript_api as yta
    except ImportError:
        return [], "", "youtube-transcript-api not installed (run install.sh pip init .)"
    langs = [lang] if lang else [x.split(".")[0] for x in ENV.caption_langs().split(",") if x and "." not in x]
    if lang:
        langs = [lang] + [x for x in langs if x != lang]
    try:
        cls = getattr(yta, "YouTubeTranscriptApi", None)
        if cls is not None and hasattr(cls, "fetch"):
            proxy = ENV.youtube_proxy()
            if proxy:
                from youtube_transcript_api.proxies import GenericProxyConfig
                api = cls(proxy_config=GenericProxyConfig(http_url=proxy, https_url=proxy))
            else:
                api = cls()
            fetched = api.fetch(video_id, languages=langs)
            snippets = getattr(fetched, "snippets", None)
            if snippets is None:
                snippets = fetched
            rows = [_snippet_pair(s) for s in snippets]
            return rows, getattr(fetched, "language_code", "") or "", None
        legacy = getattr(yta, "get_transcript", None)
        if legacy is None:
            return [], "", "youtube-transcript-api: no fetch() and no get_transcript()"
        rows = [_snippet_pair(s) for s in legacy(video_id, languages=langs)]
        return rows, langs[0] if langs else "", None
    except Exception as exc:  # TranscriptsDisabled, NoTranscriptFound, 429, IP block…
        return [], "", f"{type(exc).__name__}: {str(exc)[:200]}"


def ytdlp_captions(url: str, lang: str | None, workdir: Path) -> tuple[list[tuple[float, str]], str, str | None]:
    """Tier 2 — yt-dlp subtitles download + VTT parse."""
    langs = ",".join(lang_list(lang))
    args = ["--skip-download", "--write-subs", "--write-auto-subs",
            "--sub-langs", langs, "--sub-format", "vtt", "-o", str(workdir / "%(id)s.%(ext)s"), url]
    r = yt_dlp_run(args, timeout=600)
    files = sorted(workdir.glob("*.*.vtt"))
    if not files:
        err = (r.stderr or r.stdout).strip()[-300:]
        return [], "", f"no subtitle file ({err})"
    # pick the first file matching the requested language order
    chosen = files[0]
    for pref in lang_list(lang):
        code = pref.split(".")[0]
        hit = [f for f in files if f".{code}." in f.name]
        if hit:
            chosen = hit[0]
            break
    code = chosen.name.split(".")[-2] if chosen.name.count(".") >= 2 else ""
    return parse_subtitle_file(chosen), code, None


# --------------------------------------------------------------------------
# audio + whisper
# --------------------------------------------------------------------------
def fetch_audio(url: str, workdir: Path) -> tuple[Path, str | None]:
    """Download the audio track (yt-dlp) and convert to 16 kHz mono WAV."""
    outtmpl = str(workdir / "audio.%(ext)s")
    r = yt_dlp_run(["-f", "bestaudio/best", "-o", outtmpl, url], timeout=3600)
    if r.returncode != 0:
        raise SystemExit(f"yt-dlp failed: {(r.stderr or r.stdout).strip()[-400:]}")
    media = next(p for p in workdir.glob("audio.*") if p.suffix != ".part")
    wav = workdir / "audio.wav"
    ff = shutil.which("ffmpeg")
    if not ff:
        raise SystemExit("ffmpeg not found on PATH — install it (apt-get install -y ffmpeg)")
    r2 = subprocess.run([ff, "-y", "-hide_banner", "-loglevel", "error",
                         "-i", str(media), "-vn", "-ac", "1", "-ar", "16000", str(wav)],
                        capture_output=True, text=True)
    if r2.returncode != 0:
        raise SystemExit(f"ffmpeg failed: {r2.stderr.strip()[-300:]}")
    return wav, media.suffix


def pick_model_device() -> tuple[str, str]:
    device = ENV.whisper_device()
    if device == "auto":
        device = "cpu"
        try:
            import ctranslate2
            if ctranslate2.get_cuda_device_count() > 0:
                device = "cuda"
        except Exception:
            pass
    compute = ENV.whisper_compute_type() or ("float16" if device == "cuda" else "int8")
    return device, compute


def transcribe_file(audio: Path, *, model: str | None, lang: str | None,
                    prompt: str | None, beam: int | None, folder: Path, ident: str) -> dict:
    from faster_whisper import WhisperModel

    model_name = model or ENV.whisper_model()
    device, compute = pick_model_device()
    beam_size = beam if beam is not None else (1 if model_name in ("tiny", "base") else 5)
    log(f"faster-whisper: model={model_name} device={device} compute={compute} beam={beam_size}")
    wmodel = WhisperModel(model_name, device=device, compute_type=compute)
    segments_iter, info = wmodel.transcribe(
        str(audio),
        language=lang or ENV.whisper_language() or None,
        beam_size=beam_size,
        vad_filter=True,
        initial_prompt=prompt or None,
    )
    segments: list[dict] = []
    txt = folder / "transcript.txt"
    folder.mkdir(parents=True, exist_ok=True)
    with txt.open("w", encoding="utf-8") as f:
        for i, seg in enumerate(segments_iter, 1):
            text = seg.text.strip()
            if not text:
                continue
            segments.append({"start": float(seg.start), "end": float(seg.end), "text": text})
            f.write(f"[{fmt_clock(seg.start)}] {text}\n")
            f.flush()
            if i % 25 == 0:
                log(f"  {i} segments — {fmt_clock(seg.end)}")
    language = getattr(info, "language", None) or (lang or "")
    paths = write_outputs(folder, segments, {
        "id": ident, "source": "whisper", "model": model_name,
        "language": language, "language_probability": getattr(info, "language_probability", None),
        "duration": getattr(info, "duration", None), "audio_seconds": getattr(info, "duration", None),
    })
    return {"ok": True, "tier": "whisper", "language": language, "model": model_name, **paths}


# --------------------------------------------------------------------------
# commands
# --------------------------------------------------------------------------
def cmd_info(args: argparse.Namespace) -> None:
    emit(probe(args.url))


def cmd_captions(args: argparse.Namespace) -> None:
    vid = youtube_id(args.url)
    segs: list[tuple[float, str]] = []
    language = ""
    tier = ""
    errors: list[str] = []
    if vid:
        rows, language, err = api_captions(vid, args.lang)
        if rows:
            segs, tier = rows, "captions-api"
        elif err:
            errors.append(f"api: {err}")
    if not segs:
        with tempfile.TemporaryDirectory(prefix="vt-subs-") as tmp:
            rows, language, err = ytdlp_captions(args.url, args.lang, Path(tmp))
        if rows:
            segs, tier = rows, "captions-ytdlp"
        elif err:
            errors.append(f"ytdlp: {err}")
    if not segs:
        emit({"ok": False, "errors": errors, "next": "run with --force-whisper (or cli.py audio + transcribe)"})
        return
    rows = dedupe_rows(segs)
    segments = [{"start": s, "end": None, "text": t} for s, t in rows]
    folder = ENV.output_dir() / (args.name or vid or "captions")
    paths = write_outputs(folder, segments, {"id": vid or "", "source": tier, "language": language,
                                             "duration": None})
    emit({"ok": True, "tier": tier, "language": language, "segments": len(segments),
          **paths, "text": " ".join(t for _, t in rows)})


def cmd_audio(args: argparse.Namespace) -> None:
    folder = ENV.output_dir() / (args.name or youtube_id(args.url) or "audio")
    folder.mkdir(parents=True, exist_ok=True)
    wav, src_ext = fetch_audio(args.url, folder)
    emit({"ok": True, "audio": str(wav), "source_ext": src_ext})


def cmd_transcribe(args: argparse.Namespace) -> None:
    src = Path(args.file).expanduser()
    if not src.is_file():
        raise SystemExit(f"file not found: {src}")
    ident = args.name or src.stem
    folder = ENV.output_dir() / ident
    emit(transcribe_file(src, model=args.model, lang=args.lang, prompt=args.prompt,
                         beam=args.beam, folder=folder, ident=ident))


def cmd_run(args: argparse.Namespace) -> None:
    url = args.url
    local = Path(url).expanduser()
    if local.is_file():
        ident = args.name or local.stem
        emit(transcribe_file(local, model=args.model, lang=args.lang, prompt=args.prompt,
                             beam=args.beam, folder=ENV.output_dir() / ident, ident=ident))
        return
    vid = youtube_id(url)
    if not args.force_whisper:
        ns = argparse.Namespace(url=url, lang=args.lang, name=args.name)
        # captions tier — reuse the same logic as `captions`
        saved_ok = False
        segs: list[tuple[float, str]] = []
        language = ""
        tier = ""
        errors: list[str] = []
        if vid:
            rows, language, err = api_captions(vid, args.lang)
            if rows:
                segs, tier = rows, "captions-api"
            elif err:
                errors.append(f"api: {err}")
        if not segs:
            with tempfile.TemporaryDirectory(prefix="vt-subs-") as tmp:
                rows, language, err = ytdlp_captions(url, args.lang, Path(tmp))
            if rows:
                segs, tier = rows, "captions-ytdlp"
            elif err:
                errors.append(f"ytdlp: {err}")
        if segs:
            rows = dedupe_rows(segs)
            segments = [{"start": s, "end": None, "text": t} for s, t in rows]
            folder = ENV.output_dir() / (args.name or vid or "captions")
            paths = write_outputs(folder, segments, {"id": vid or "", "source": tier,
                                                     "language": language, "duration": None})
            emit({"ok": True, "tier": tier, "language": language, "segments": len(segments),
                  **paths, "text": " ".join(t for _, t in rows)})
            return
        log(f"no captions ({'; '.join(errors)}) → whisper")
    ident = args.name or vid or "media"
    folder = ENV.output_dir() / ident
    folder.mkdir(parents=True, exist_ok=True)
    wav, _ = fetch_audio(url, folder)
    emit(transcribe_file(wav, model=args.model, lang=args.lang, prompt=args.prompt,
                         beam=args.beam, folder=folder, ident=ident))


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="video-transcription", description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    pi = sub.add_parser("info", help="metadata and caption languages of a URL")
    pi.add_argument("url")
    pi.set_defaults(func=cmd_info)

    pc = sub.add_parser("captions", help="captions only (API → yt-dlp subtitles)")
    pc.add_argument("url")
    pc.add_argument("--language", "--lang", dest="lang", help="preferred language code (fr, en, he …)")
    pc.add_argument("--name", help="output folder name (default: video id)")
    pc.set_defaults(func=cmd_captions)

    pa = sub.add_parser("audio", help="download audio → 16 kHz mono WAV")
    pa.add_argument("url")
    pa.add_argument("--name")
    pa.set_defaults(func=cmd_audio)

    pt = sub.add_parser("transcribe", help="faster-whisper on a local media file")
    pt.add_argument("file")
    pt.add_argument("--model", help="tiny|base|small|medium|large-v3 or local model path")
    pt.add_argument("--language", "--lang", dest="lang", help="ISO language code")
    pt.add_argument("--prompt", help="initial_prompt — expected vocabulary, names")
    pt.add_argument("--beam", type=int, help="beam size (default: 1 base/tiny, else 5)")
    pt.add_argument("--name", help="output folder name")
    pt.set_defaults(func=cmd_transcribe)

    pr = sub.add_parser("run", help="captions first, whisper fallback")
    pr.add_argument("url", help="URL or local file")
    pr.add_argument("--language", "--lang", dest="lang", help="preferred language code (fr, en, he …)")
    pr.add_argument("--model")
    pr.add_argument("--prompt")
    pr.add_argument("--beam", type=int)
    pr.add_argument("--name")
    pr.add_argument("--force-whisper", action="store_true", help="skip the captions tiers")
    pr.set_defaults(func=cmd_run)
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    args.func(args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
