# `gcloud alloydb clusters`

Provide commands for managing AlloyDB clusters. Back to [clusters](../clusters.md).

### `update`  ⚠️ write

Update an AlloyDB cluster within a given project and region.

```bash
gcloud alloydb clusters update CLUSTER --region
gcloud alloydb clusters update my-cluster --region=us-central1 --automated-backup-start-times=12:00 --automated-backup-days-of-week=MONDAY --automated-backup-retention-count=10
```

- `--region`: Regional location (e.g. `asia-east1`, `us-east1`). See the full list of…
- `--automated-backup-start-times`: Comma-separated list of times during the day to start a backup. At least one…
- `--automated-backup-days-of-week`: Comma-separated list of days of the week to perform a backup. At least one day…
- `--automated-backup-retention-count`: Number of most recent successful backups retained.

Flags: `--async`, `--automated-backup-encryption-key`, `--automated-backup-encryption-key-keyring`, `--automated-backup-encryption-key-location`, `--automated-backup-encryption-key-project`, `--automated-backup-retention-period`, `--automated-backup-window`, `--continuous-backup-encryption-key`, `--continuous-backup-encryption-key-keyring`, `--continuous-backup-encryption-key-location`, `--continuous-backup-encryption-key-project`, `--continuous-backup-recovery-window-days`, `--deny-maintenance-period-end-date`, `--deny-maintenance-period-start-date`, `--deny-maintenance-period-time`, `--disable-automated-backup`, `--enable-continuous-backup`, `--enable-dataplex-integration`, `--maintenance-version`, `--maintenance-window-any` (+6 more: `--help`)
