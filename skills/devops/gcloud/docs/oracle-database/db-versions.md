# `gcloud oracle-database db-versions`

Manage Db Version resources. Back to [index](index.md).

### `list`

List all DbVersions.

```bash
gcloud oracle-database db-versions list --location
gcloud oracle-database db-versions list --location=us-east4 --filter="db-system-shape=db-system-shape AND storage-management=storage-management"
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--filter`: Apply a Boolean filter _EXPRESSION_ to each resource item to be listed. If the…

Flags: `--limit`, `--page-size`, `--sort-by`, `--uri`
