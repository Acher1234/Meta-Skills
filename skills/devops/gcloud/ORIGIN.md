# Origin

First-party skill for the [Google Cloud CLI](https://cloud.google.com/sdk/gcloud) (`gcloud`).
Nothing is vendored: `gcloud` is installed by the user (https://cloud.google.com/sdk/docs/install).

**Compatible version: gcloud 596.0.2.**

| Part | Source |
|------|--------|
| `docs/groups*.md`, `docs/<group>/` | Generated from the gcloud CLI tree (`gcloud meta cli-trees update`): GA commands only, summaries, synopses, official examples and flag descriptions from gcloud's own help |
| `SKILL.md`, `docs/shared.md`, `docs/auth.md` | Written for Meta-Skills (docs only: the skill runs no code of its own) |

Refresh (maintainers only, never run by the skill):

```bash
gcloud components update
gcloud meta cli-trees update --commands=gcloud --directory=/tmp/gcloud-tree
~/.meta-skills/.venv/bin/python meta-scripts/gen_docs.py --tree /tmp/gcloud-tree/gcloud.json
```

Then update the version here and in `SKILL.md`. Design choices: [arch.md](arch.md).
