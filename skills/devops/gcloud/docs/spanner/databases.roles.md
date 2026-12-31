# `gcloud spanner databases roles`

Manage Cloud Spanner database roles. Back to [index](index.md).

### `list`

List the Cloud Spanner database roles defined in the given database.

```bash
gcloud spanner databases roles list --database
gcloud spanner databases roles list --instance=my-instance-id --database=my-database-id
```

- `--database`: ID of the database or fully qualified identifier for the database. To set the…
- `--instance`: The Cloud Spanner instance for the database. To set the `instance` attribute:…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
