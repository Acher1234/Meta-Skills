"""daily-news settings: report languages, focus topics, source tweaks, Reddit app credentials."""

from __future__ import annotations

import re
import sys
from collections.abc import Mapping
from pathlib import Path

from common.skill_env import SkillEnv, env_load_main

DEFAULT_OUTPUT_DIR = "~/daily-news"
KEYS = (
    "DAILY_NEWS_LANGS", "DAILY_NEWS_FOCUS", "DAILY_NEWS_SOURCES_ADD", "DAILY_NEWS_SOURCES_REMOVE",
    "DAILY_NEWS_REDDIT", "REDDIT_CLIENT_ID", "REDDIT_CLIENT_SECRET", "DAILY_NEWS_INCLUDE_SHORTS",
    "DAILY_NEWS_OUTPUT_DIR",
)


class DailyNewsSkillEnv(SkillEnv):
    required_keys = ()

    def __init__(self) -> None:
        super().__init__("daily-news", Path(__file__))

    def apply_defaults(self, values: Mapping[str, str]) -> dict[str, str]:
        out = {k: str(values.get(k, "")).strip() for k in KEYS}
        out["DAILY_NEWS_LANGS"] = out["DAILY_NEWS_LANGS"] or "fr"
        out["DAILY_NEWS_OUTPUT_DIR"] = out["DAILY_NEWS_OUTPUT_DIR"] or DEFAULT_OUTPUT_DIR
        return out

    def verify(self, values: dict[str, str]) -> dict[str, str]:
        bad = [x for x in self._split(values["DAILY_NEWS_LANGS"], ",") if not re.fullmatch(r"[a-z]{2}", x)]
        if bad:
            raise SystemExit(f"DAILY_NEWS_LANGS: {bad} are not ISO 639-1 codes ({self.env_path()})")
        return dict(values)

    @staticmethod
    def _split(s: str, sep: str = "|") -> list[str]:
        return [x.strip() for x in s.split(sep) if x.strip()]

    # --- typed accessors -------------------------------------------------
    def langs(self) -> list[str]:
        return self._split(self.env["DAILY_NEWS_LANGS"], ",")

    def focus(self) -> list[tuple[str, list[str]]]:
        """"Topic: kw, kw | Topic" -> [(topic, [keywords])]; no keywords = the topic name."""
        out = []
        for block in self._split(self.env["DAILY_NEWS_FOCUS"]):
            name, _, kws = block.partition(":")
            out.append((name.strip(), [k.strip().lower() for k in kws.split(",") if k.strip()] or [name.strip().lower()]))
        return out

    def sources_add(self) -> list[str]:
        return self._split(self.env["DAILY_NEWS_SOURCES_ADD"])

    def sources_remove(self) -> set[str]:
        return {x.lower() for x in self._split(self.env["DAILY_NEWS_SOURCES_REMOVE"])}

    def reddit(self) -> list[str]:
        return self._split(self.env["DAILY_NEWS_REDDIT"])

    def reddit_app(self) -> tuple[str, str]:
        return self.env["REDDIT_CLIENT_ID"], self.env["REDDIT_CLIENT_SECRET"]

    def include_shorts(self) -> bool:
        return self.env["DAILY_NEWS_INCLUDE_SHORTS"].lower() in ("1", "true", "yes")

    def output_dir(self) -> Path:
        return Path(self.env["DAILY_NEWS_OUTPUT_DIR"]).expanduser()

    def state_dir(self) -> Path:
        return self.env_path().parent / "state"


ENV = DailyNewsSkillEnv()

if __name__ == "__main__":
    raise SystemExit(env_load_main(ENV, sys.argv[1:]))
