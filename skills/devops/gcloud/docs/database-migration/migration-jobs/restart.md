# `gcloud database-migration migration-jobs`

Manage Database Migration Service migration jobs. Back to [migration-jobs](../migration-jobs.md).

### `restart`  ⚠️ write

Restart a Database Migration Service migration job.

```bash
gcloud database-migration migration-jobs restart MIGRATION_JOB
gcloud database-migration migration-jobs restart MIGRATION_JOB --region=us-central1
gcloud database-migration migration-jobs restart MIGRATION_JOB --region=us-central1 --skip-validation
```

- `--region`: The Cloud region for the migration_job. To set the `region` attribute: *…
- `--skip-validation`: Restart the migration job without running prior configuration verification.

Flags: `--databases-filter`, `--endpoint-mode`, `--restart-failed-objects`
