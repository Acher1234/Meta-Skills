# `gcloud alloydb clusters`

Provide commands for managing AlloyDB clusters. Back to [clusters](../clusters.md).

### `migrate-cloud-sql`  ⚠️ write

Migrate Cloud SQL instance to an AlloyDB cluster using an existing Cloud SQL backup.

```bash
gcloud alloydb clusters migrate-cloud-sql CLUSTER --cloud-sql-instance-id --cloud-sql-project-id --password --region
gcloud alloydb clusters migrate-cloud-sql my-alloydb-cluster --region=us-central1 --cloud-sql-project-id=my-cloud-sql-project-id --cloud-sql-instance-id=my-cloud-sql-cluster-id --cloud-sql-backup-id=my-cloud-sql-backup-id
```

- `--region`: Regional location (e.g. `asia-east1`, `us-east1`). See the full list of…
- `--password`: Initial postgres user password to set up during cluster creation.
- `--cloud-sql-project-id`: CloudSQL project to migrate from. This must be the project ID (myProject).
- `--cloud-sql-instance-id`: CloudSQL instance ID to migrate from. This must be the instance ID (myInstance).
- `--cloud-sql-backup-id`: CloudSQL backup ID to migrate from. This must be the backup ID (myBackup).

Flags: `--allocated-ip-range-name`, `--async`, `--automated-backup-days-of-week`, `--automated-backup-encryption-key`, `--automated-backup-encryption-key-keyring`, `--automated-backup-encryption-key-location`, `--automated-backup-encryption-key-project`, `--automated-backup-retention-count`, `--automated-backup-retention-period`, `--automated-backup-start-times`, `--automated-backup-window`, `--continuous-backup-encryption-key`, `--continuous-backup-encryption-key-keyring`, `--continuous-backup-encryption-key-location`, `--continuous-backup-encryption-key-project`, `--continuous-backup-recovery-window-days`, `--database-version`, `--deny-maintenance-period-end-date`, `--deny-maintenance-period-start-date`, `--deny-maintenance-period-time` (+13 more: `--help`)
