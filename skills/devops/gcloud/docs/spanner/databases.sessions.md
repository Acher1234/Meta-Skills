# `gcloud spanner databases sessions`

Manage the sessions for Cloud Spanner databases. Back to [index](index.md).

### `delete`  ⚠️ write

Delete a Cloud Spanner session.

```bash
gcloud spanner databases sessions delete SESSION
gcloud spanner databases sessions delete my-session-id --instance=my-instance-id --database=my-database-id
```

- `--instance`: The Cloud Spanner instance for the session. To set the `instance` attribute: *…
- `--database`: The Cloud Spanner database for the session. To set the `database` attribute: *…

### `list`

List the Cloud Spanner sessions contained within the given database.

```bash
gcloud spanner databases sessions list --database
gcloud spanner databases sessions list --instance=my-instance-id --database=my-database-id
```

- `--database`: ID of the database or fully qualified identifier for the database. To set the…
- `--instance`: The Cloud Spanner instance for the database. To set the `instance` attribute:…

Flags: `--filter`, `--limit`, `--page-size`, `--server-filter`, `--sort-by`, `--uri`
