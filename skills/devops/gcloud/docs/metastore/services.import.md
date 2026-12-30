# `gcloud metastore services import`

Import metadata into a Dataproc Metastore service. Back to [index](index.md).

### `gcs`  ⚠️ write

Import metadata into a Dataproc Metastore service from Google Cloud Storage.

```bash
gcloud metastore services import gcs SERVICE --database-dump --import-id
gcloud metastore services import gcs my-service --import-id=my-import --description='testing description' --dump-type=mysql --database-dump=gs://database-dump
```

- `--import-id`: The ID of this metadata import.
- `--database-dump`: A Cloud Storage object URI that specifies a database dump from which to import…
- `--location`: The location of the Dataproc Metastore service. If not specified, will use…
- `--description`: The description of this metadata import.
- `--dump-type`: The type of the database dump;. If unspecified, defaults to `mysql`.…

Flags: `--async`
