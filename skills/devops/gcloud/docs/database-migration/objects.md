# `gcloud database-migration objects`

Manage Database Migration Service migration job objects. Back to [index](index.md).

### `list`

List a DMS migration job objects.

```bash
gcloud database-migration objects list --migration-job
```

- `--migration-job`: ID of the migration_job or fully qualified identifier for the migration_job.…
- `--region`: The Cloud region for the migration_job. To set the `region` attribute: *…

Flags: `--endpoint-mode`, `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `lookup`

Lookup a DMS migration job object.

```bash
gcloud database-migration objects lookup --migration-job
gcloud database-migration objects lookup --migration-job=my-job --location=us-central1 --database=my-database
```

- `--migration-job`: ID of the migration_job or fully qualified identifier for the migration_job.…
- `--region`: The Cloud region for the migration_job. To set the `region` attribute: *…
- `--database`: The name of the database to lookup.

Flags: `--endpoint-mode`, `--schema`, `--table`, `--type`
