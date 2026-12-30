# `gcloud filestore locations`

List locations where Filestore is available. Back to [index](index.md).

### `describe`

Describe a Filestore location.

```bash
gcloud filestore locations describe ZONE
gcloud filestore locations describe NAME
```

### `list`

List all Filestore locations.

```bash
gcloud filestore locations list
gcloud filestore locations list --limit=5 --sort-by=~name
```

- `--limit`: Maximum number of resources to list. The default is *unlimited*. This flag…
- `--sort-by`: Comma-separated list of resource field key names to sort by. The default order…

Flags: `--filter`, `--page-size`, `--uri`
