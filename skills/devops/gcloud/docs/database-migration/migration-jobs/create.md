# `gcloud database-migration migration-jobs`

Manage Database Migration Service migration jobs. Back to [migration-jobs](../migration-jobs.md).

### `create`  ⚠️ write

Create a Database Migration Service migration job.

```bash
gcloud database-migration migration-jobs create MIGRATION_JOB --destination --source --type
gcloud database-migration migration-jobs create my-migration-job --region=us-central1 --type=CONTINUOUS --source=cp1 --destination=cp2
gcloud database-migration migration-jobs create my-migration-job --region=us-central1 --type=CONTINUOUS --source=cp1 --destination=cp2 --peer-vpc=projects/my-project/global/networks/my-network
```

- `--type`: Type of the migration job. _TYPE_ must be one of: *ONE_TIME*, *CONTINUOUS*.
- `--source`: ID of the connection_profile or fully qualified identifier for the…
- `--destination`: ID of the connection_profile or fully qualified identifier for the…
- `--region`: The Cloud region for the migration_job. To set the `region` attribute: *…
- `--peer-vpc`: Name of the VPC network to peer with the Cloud SQL private network.

Flags: `--all-databases`, `--cmek-key`, `--cmek-keyring`, `--cmek-project`, `--commit-id`, `--conversion-workspace`, `--databases-filter`, `--display-name`, `--dump-flags`, `--dump-parallel-level`, `--dump-path`, `--dump-type`, `--endpoint-mode`, `--excluded-schemas-filter`, `--excluded-tables-filter`, `--filter`, `--labels`, `--load-parallel-level`, `--max-concurrent-cdc-connections`, `--max-concurrent-destination-connections` (+23 more: `--help`)
