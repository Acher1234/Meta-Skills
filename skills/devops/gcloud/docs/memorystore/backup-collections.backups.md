# `gcloud memorystore backup-collections backups`

Manage Backup resources. Back to [index](index.md).

### `delete`  ⚠️ write

Delete backups.

```bash
gcloud memorystore backup-collections backups delete BACKUP
gcloud memorystore backup-collections backups delete
```

- `--location`: The location id of the backup resource. To set the `location` attribute: *…

Flags: `--async`, `--backup-collection`, `--request-id`

### `describe`

Describe backups.

```bash
gcloud memorystore backup-collections backups describe BACKUP
gcloud memorystore backup-collections backups describe
```

- `--location`: The location id of the backup resource. To set the `location` attribute: *…

Flags: `--backup-collection`

### `export`

export backups.

```bash
gcloud memorystore backup-collections backups export BACKUP
gcloud memorystore backup-collections backups export
```

- `--location`: The location id of the backup resource. To set the `location` attribute: *…

Flags: `--async`, `--backup-collection`, `--gcs-bucket`

### `list`

List backups.

```bash
gcloud memorystore backup-collections backups list --backup-collection
gcloud memorystore backup-collections backups list
```

- `--backup-collection`: ID of the backupCollection or fully qualified identifier for the…
- `--location`: The location id of the backupCollection resource. To set the `location`…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
