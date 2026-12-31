# `gcloud metastore services`

Manage Dataproc Metastore services. Back to [services](../services.md).

### `restore`  ⚠️ write

Restore a Dataproc Metastore service.

```bash
gcloud metastore services restore SERVICE (--backup \| --backup-location)
gcloud metastore services restore my-service --backup=my-backup --restore-type=full
gcloud metastore services restore my-service --backup-location=gs://gcs_bucket --restore-type=full
```

- `--backup`: The backup resource to restore from. This can be the backup's ID,…
- `--backup-location`: The location of the backup artifacts to restore from. This should be a Cloud…
- `--location`: The location of the Dataproc Metastore service. If not specified, will use…
- `--restore-type`: The type of restore to perform. _RESTORE_TYPE_ must be one of: *full*::: The…

Flags: `--async`
