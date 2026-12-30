# `gcloud scc sources`

Manage Cloud SCC (Security Command Center) finding sources. Back to [index](index.md).

### `describe`

Describe a source given its display name or source id.

```bash
gcloud scc sources describe [PARENT] (--source \| --source-display-name)
gcloud scc sources describe 123456 --source-display-name="Security Scanner"
gcloud scc sources describe 123456 --source=5678
```

- `--source`: Cloud SCC specific source. It's derived from the the source's relative…
- `--source-display-name`: Source's display name must be unique amongst its siblings, for example, two…

### `list`

List Cloud Security Command Center sources.

```bash
gcloud scc sources list [PARENT]
gcloud scc sources list organizations/ORGANIZATION_ID
gcloud scc sources list folders/FOLDER_ID
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`
