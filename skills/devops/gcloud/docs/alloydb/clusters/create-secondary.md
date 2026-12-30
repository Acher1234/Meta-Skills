# `gcloud alloydb clusters`

Provide commands for managing AlloyDB clusters. Back to [clusters](../clusters.md).

### `create-secondary`  ⚠️ write

Create a new AlloyDB SECONDARY cluster within a given project.

```bash
gcloud alloydb clusters create-secondary CLUSTER --primary-cluster --region
gcloud alloydb clusters create-secondary my-cluster --region=us-central1 --primary-cluster=projects/12345/locations/us-central1/clusters/cluster1
```

- `--region`: Regional location (e.g. `asia-east1`, `us-east1`). See the full list of…
- `--primary-cluster`: AlloyDB primary cluster ID

Flags: `--allocated-ip-range-name`, `--async`, `--automated-backup-days-of-week`, `--automated-backup-encryption-key`, `--automated-backup-encryption-key-keyring`, `--automated-backup-encryption-key-location`, `--automated-backup-encryption-key-project`, `--automated-backup-retention-count`, `--automated-backup-retention-period`, `--automated-backup-start-times`, `--automated-backup-window`, `--continuous-backup-encryption-key`, `--continuous-backup-encryption-key-keyring`, `--continuous-backup-encryption-key-location`, `--continuous-backup-encryption-key-project`, `--continuous-backup-recovery-window-days`, `--enable-automated-backup`, `--enable-continuous-backup`, `--enable-dataplex-integration`, `--kms-key` (+4 more: `--help`)
