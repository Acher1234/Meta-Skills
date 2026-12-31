# `gcloud alloydb clusters`

Provide commands for managing AlloyDB clusters. Back to [clusters](../clusters.md).

### `create`  ⚠️ write

Create a new AlloyDB cluster within a given project.

```bash
gcloud alloydb clusters create CLUSTER --password --region
gcloud alloydb clusters create my-cluster --region=us-central1 --password=postgres
```

- `--region`: Regional location (e.g. `asia-east1`, `us-east1`). See the full list of…
- `--password`: Initial postgres user password to set up during cluster creation.

Flags: `--allocated-ip-range-name`, `--async`, `--automated-backup-days-of-week`, `--automated-backup-encryption-key`, `--automated-backup-encryption-key-keyring`, `--automated-backup-encryption-key-location`, `--automated-backup-encryption-key-project`, `--automated-backup-retention-count`, `--automated-backup-retention-period`, `--automated-backup-start-times`, `--automated-backup-window`, `--backupdr-backup-plan`, `--continuous-backup-encryption-key`, `--continuous-backup-encryption-key-keyring`, `--continuous-backup-encryption-key-location`, `--continuous-backup-encryption-key-project`, `--continuous-backup-recovery-window-days`, `--database-version`, `--deny-maintenance-period-end-date`, `--deny-maintenance-period-start-date` (+14 more: `--help`)
