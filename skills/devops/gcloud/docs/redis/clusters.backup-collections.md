# `gcloud redis clusters backup-collections`

Manage backup collections of Memorystore for Redis Cluster instances. Back to [index](index.md).

### `describe`

Show metadata for a backup collection.

```bash
gcloud redis clusters backup-collections describe BACKUP_COLLECTION
```

- `--region`: The name of the Redis region of the backup collection. Overrides the default…

### `list`

List backup collections in a region.

```bash
gcloud redis clusters backup-collections list
gcloud redis clusters backup-collections list --region=us-central1 --limit=5
```

- `--region`: ID of the region or fully qualified identifier for the region. To set the…
- `--limit`: Maximum number of resources to list. The default is *unlimited*. This flag…

Flags: `--filter`, `--page-size`, `--sort-by`, `--uri`
