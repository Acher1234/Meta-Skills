# `gcloud database-migration migration-jobs`

Manage Database Migration Service migration jobs. Back to [migration-jobs](../migration-jobs.md).

### `update`  ⚠️ write

Update a Database Migration Service migration job.

```bash
gcloud database-migration migration-jobs update MIGRATION_JOB
gcloud database-migration migration-jobs update my-migration-job --region=us-central1 --source=new-src --destination=new-dest
gcloud database-migration migration-jobs update my-migration-job --region=us-central1 --display-name=new-name
```

- `--region`: The Cloud region for the migration_job. To set the `region` attribute: *…
- `--source`: ID of the connection_profile or fully qualified identifier for the…
- `--destination`: ID of the connection_profile or fully qualified identifier for the…
- `--display-name`: A user-friendly name for the migration job. The display name can include…

Flags: `--all-databases`, `--commit-id`, `--databases-filter`, `--dump-flags`, `--dump-parallel-level`, `--dump-path`, `--dump-type`, `--endpoint-mode`, `--excluded-schemas-filter`, `--excluded-tables-filter`, `--filter`, `--load-parallel-level`, `--max-concurrent-cdc-connections`, `--max-concurrent-destination-connections`, `--max-concurrent-full-dump-connections`, `--peer-vpc`, `--postgres-max-additional-subscriptions`, `--schemas-filter`, `--sqlserver-dag-linked-server`, `--sqlserver-dag-source-ag` (+16 more: `--help`)
