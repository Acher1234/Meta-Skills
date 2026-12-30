"""video-transcription skill settings (no credentials — only defaults)."""

from __future__ import annotations

import sys
from collections.abc import Mapping
from pathlib import Path

from common.skill_env import SkillEnv, env_load_main

DEFAULT_MODEL = "base"
DEFAULT_CAPTION_LANGS = "fr.*,fr,en.*,en"
DEFAULT_OUTPUT_DIR = "~/transcripts/video-transcription"


class VideoTranscriptionSkillEnv(SkillEnv):
    required_keys = ()

    def __init__(self) -> None:
        super().__init__("video-transcription", Path(__file__))

    def apply_defaults(self, values: Mapping[str, str]) -> dict[str, str]:
        out = dict(values)
        if not out.get("WHISPER_MODEL", "").strip():
            out["WHISPER_MODEL"] = DEFAULT_MODEL
        if not out.get("WHISPER_DEVICE", "").strip():
            out["WHISPER_DEVICE"] = "auto"
        if not out.get("CAPTION_LANGS", "").strip():
            out["CAPTION_LANGS"] = DEFAULT_CAPTION_LANGS
        if not out.get("OUTPUT_DIR", "").strip():
            out["OUTPUT_DIR"] = DEFAULT_OUTPUT_DIR
        return out

    def verify(self, values: dict[str, str]) -> dict[str, str]:
        model = values.get("WHISPER_MODEL", DEFAULT_MODEL).strip() or DEFAULT_MODEL
        device = values.get("WHISPER_DEVICE", "auto").strip().lower() or "auto"
        if device not in {"auto", "cpu", "cuda"}:
            raise SystemExit(
                f"WHISPER_DEVICE={device!r} invalid — use auto | cpu | cuda ({self.env_path()})"
            )
        return {
            "WHISPER_MODEL": model,
            "WHISPER_DEVICE": device,
            "WHISPER_COMPUTE_TYPE": values.get("WHISPER_COMPUTE_TYPE", "").strip(),
            "WHISPER_LANGUAGE": values.get("WHISPER_LANGUAGE", "").strip(),
            "CAPTION_LANGS": values.get("CAPTION_LANGS", DEFAULT_CAPTION_LANGS).strip(),
            "OUTPUT_DIR": values.get("OUTPUT_DIR", DEFAULT_OUTPUT_DIR).strip(),
            "YTDLP_JS_RUNTIME": values.get("YTDLP_JS_RUNTIME", "").strip(),
            "YTDLP_POT_BASE_URL": values.get("YTDLP_POT_BASE_URL", "").strip(),
            "YTDLP_EXTRA_ARGS": values.get("YTDLP_EXTRA_ARGS", "").strip(),
            "YOUTUBE_PROXY": values.get("YOUTUBE_PROXY", "").strip(),
        }

    # --- typed accessors -------------------------------------------------
    def whisper_model(self) -> str:
        return self.env.get("WHISPER_MODEL", DEFAULT_MODEL)

    def whisper_device(self) -> str:
        return self.env.get("WHISPER_DEVICE", "auto")

    def whisper_compute_type(self) -> str:
        return self.env.get("WHISPER_COMPUTE_TYPE", "")

    def whisper_language(self) -> str:
        return self.env.get("WHISPER_LANGUAGE", "")

    def caption_langs(self) -> str:
        return self.env.get("CAPTION_LANGS", DEFAULT_CAPTION_LANGS)

    def output_dir(self) -> Path:
        return Path(self.env.get("OUTPUT_DIR", DEFAULT_OUTPUT_DIR)).expanduser()

    def youtube_proxy(self) -> str:
        return self.env.get("YOUTUBE_PROXY", "")

    def ytdlp_extra_args(self) -> list[str]:
        args: list[str] = []
        if self.youtube_proxy():
            args += ["--proxy", self.youtube_proxy()]
        js = self.env.get("YTDLP_JS_RUNTIME", "")
        if js:
            args += ["--js-runtimes", f"node:{js}", "--remote-components", "ejs:github"]
        pot = self.env.get("YTDLP_POT_BASE_URL", "")
        if pot:
            args += ["--extractor-args", f"youtubepot-bgutilhttp:base_url={pot}"]
        extra = self.env.get("YTDLP_EXTRA_ARGS", "")
        if extra:
            args += extra.split()
        return args


ENV = VideoTranscriptionSkillEnv()

if __name__ == "__main__":
    raise SystemExit(env_load_main(ENV, sys.argv[1:]))
