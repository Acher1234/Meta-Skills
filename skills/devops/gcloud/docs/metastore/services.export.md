# `gcloud metastore services export`

Export metadata from a Dataproc Metastore service. Back to [index](index.md).

### `gcs`  ⚠️ write

Export metadata from a Dataproc Metastore service to Google Cloud Storage.

```bash
gcloud metastore services export gcs SERVICE --destination-folder
gcloud metastore services export gcs my-metastore-service --location=us-central1 --destination-folder=gs://my-bucket/destination-folder
```

- `--destination-folder`: A Cloud Storage URI of a folder that metadata is exported to, in the format…
- `--location`: The location of the Dataproc Metastore service. If not specified, will use…

Flags: `--async`, `--dump-type`
