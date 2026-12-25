# Origin

First-party skill, built for Meta-Skills in December 2026 from daily prototype runs
(21–25 Dec 2026). No upstream code is vendored.

## Design choices

- **Feeds, not scraping**: v1 reads only public RSS/Atom feeds and keyless APIs
  (Hacker News Firebase API, Hugging Face daily papers, CISA KEV). Stdlib fetching,
  retries on 429/5xx; YouTube channels through their Atom feed.
- **Agent curates, code renders**: the CLI collects and renders; the agent reads a compact
  digest, writes `report.json` citing items by `["Source", i]`, and `check` turns references
  into URLs — no hand-typed links.
- **Translation by a cheaper sub-agent** with a fixed brief (`references/translate.md`);
  `check` compares the structure with the primary report.
- **Reddit only through the official API** with the user's own app credentials:
  anonymous `.rss` / `.json` endpoints are refused, and the skill does not work around it.
- **Transcripts** delegated to the `video-transcription` skill (captions only).
- **Cost** measured from the Claude Code session log, sub-agents included, priced at the
  public API rates.
