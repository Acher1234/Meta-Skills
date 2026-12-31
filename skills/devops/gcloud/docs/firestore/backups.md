# `gcloud firestore backups`

The set of commands to manage backups for Cloud Firestore. Back to [index](index.md).

### `delete`  ⚠️ write

Deletes a Cloud Firestore backup.

```bash
gcloud firestore backups delete --backup --location
```

- `--location`: The location to operate on. Available locations are listed at…
- `--backup`: The backup to operate on. For example, to operate on backup…

### `describe`

Retrieves information about a Cloud Firestore backup.

```bash
gcloud firestore backups describe --backup --location
```

- `--location`: The location to operate on. Available locations are listed at…
- `--backup`: The backup to operate on. For example, to operate on backup…

### `list`

List backups available to Cloud Firestore.

```bash
gcloud firestore backups list
```

- `--location`: The location to operate on. Available locations are listed at…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
