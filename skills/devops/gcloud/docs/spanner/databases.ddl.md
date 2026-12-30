# `gcloud spanner databases ddl`

Manage the DDL for Cloud Spanner databases. Back to [index](index.md).

### `describe`

Describe the DDL for a Cloud Spanner database.

```bash
gcloud spanner databases ddl describe DATABASE
gcloud spanner databases ddl describe my-database-id --instance=my-instance-id
```

- `--instance`: The Cloud Spanner instance for the database. To set the `instance` attribute:…

Flags: `--filter`, `--include-proto-descriptors`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update the DDL for a Cloud Spanner database.

```bash
gcloud spanner databases ddl update DATABASE
gcloud spanner databases ddl update my-database-id --instance=my-instance-id --ddl='ALTER TABLE test_table ADD COLUMN a INT64'
```

- `--instance`: The Cloud Spanner instance for the database. To set the `instance` attribute:…
- `--ddl`: Semi-colon separated DDL (data definition language) statements to run inside…

Flags: `--async`, `--ddl-file`, `--proto-descriptors-file`
