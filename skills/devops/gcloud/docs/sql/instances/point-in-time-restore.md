# `gcloud sql instances`

Provide commands for managing Cloud SQL instances. Back to [instances](../instances.md).

### `point-in-time-restore`  ⚠️ write

Performs a point in time restore for a Cloud SQL instance managed by Google Cloud Backup and Disaster Recovery (DR) Service.

```bash
gcloud sql instances point-in-time-restore DATASOURCE TARGET POINT_IN_TIME
gcloud sql instances point-in-time-restore datasource target-instance '2012-11-15T16:19:00.094Z'
gcloud sql instances point-in-time-restore datasource target-instance '2012-11-15T16:19:00.094Z' --region=us-central1
```

- `--zone`: Preferred Compute Engine zone (e.g. us-central1-a, us-central1-b, etc.).
- `--region`: Regional location (e.g. asia-east1, us-east1). See the full list of regions at…

Flags: `--activation-policy`, `--active-directory-dns-servers`, `--active-directory-domain`, `--active-directory-mode`, `--active-directory-organizational-unit`, `--active-directory-secret-manager-key`, `--allocated-ip-range-name`, `--allowed-psc-projects`, `--assign-ip`, `--async`, `--audit-bucket-path`, `--audit-retention-interval`, `--audit-upload-interval`, `--authorized-networks`, `--availability-type`, `--backup`, `--backup-location`, `--backup-start-time`, `--collation`, `--connector-enforcement` (+50 more: `--help`)
