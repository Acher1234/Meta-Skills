# `gcloud redis clusters backups`

Manage backups of Memorystore for Redis Cluster instances. Back to [index](index.md).

### `delete`  ⚠️ write

Delete a Memorystore for Redis Cluster backup.

```bash
gcloud redis clusters backups delete BACKUP
gcloud redis clusters backups delete my-backup --backup-collection=my-backup-collection --region=us-central1
```

- `--region`: The name of the Redis region of the backup. Overrides the default redis/region…
- `--backup-collection`: The name of the Redis cluster backup collection. To set the…

Flags: `--async`

### `describe`

Show metadata for a Memorystore for Redis Cluster backup.

```bash
gcloud redis clusters backups describe BACKUP
gcloud redis clusters backups describe my-backup --backup_collection=my-collection --region=us-central1
```

- `--region`: The name of the Redis region of the backup. Overrides the default redis/region…

Flags: `--backup-collection`

### `export`

Export a Redis cluster backup to a Google Cloud Storage bucket.

```bash
gcloud redis clusters backups export BACKUP --gcs-bucket
gcloud redis clusters backups export my-backup --backup-collection=my-collection --region=us-central1 --bucket-name=my-bucket
```

- `--gcs-bucket`: The name of the Google Cloud Storage bucket to export the backup to.
- `--region`: The name of the Redis region of the backup. Overrides the default redis/region…
- `--backup-collection`: The name of the Redis cluster backup collection. To set the…

Flags: `--async`

### `list`

List backups under a backup collection in a region.

```bash
gcloud redis clusters backups list --backup-collection
gcloud redis clusters backups list --backup-collection=my-collection --region=us-central1 --limit=5
```

- `--backup-collection`: ID of the backup collection or fully qualified identifier for the backup…
- `--region`: The name of the Redis region of the backup collection. Overrides the default…
- `--limit`: Maximum number of resources to list. The default is *unlimited*. This flag…

Flags: `--filter`, `--page-size`, `--sort-by`, `--uri`
