# `gcloud metastore services`

Manage Dataproc Metastore services. Back to [services](../services.md).

### `query-metadata`  ⚠️ write

Execute a SQL query against a Dataproc Metastore Service's metadata.

```bash
gcloud metastore services query-metadata SERVICE --query
gcloud metastore services query-metadata my-metastore-service --location=us-central1
```

- `--query`: Use Google Standard SQL query for Cloud Spanner and MySQL query syntax for…
- `--location`: Location to which the service belongs. To set the `location` attribute: *…

Flags: `--format`
