# `gcloud sql instances`

Provide commands for managing Cloud SQL instances. Back to [instances](../instances.md).

### `create`  ⚠️ write

Creates a new Cloud SQL instance.

```bash
gcloud sql instances create INSTANCE
gcloud sql instances create prod-instance --database-version=MYSQL_8_0 --cpu=2 --memory=4GB --region=us-central1 --root-password=password123
gcloud sql instances create prod-instance --database-version=POSTGRES_15 --cpu=2 --memory=8GiB --zone=us-central1-a --root-password=password123
```

- `--region`: Regional location (e.g. asia-east1, us-east1). See the full list of regions at…
- `--zone`: Preferred Compute Engine zone (e.g. us-central1-a, us-central1-b, etc.).
- `--database-version`: The database engine type and versions. If left unspecified, MYSQL_8_0 is used.…
- `--cpu`: Whole number value indicating how many cores are desired in the machine. Both…
- `--memory`: Whole number value indicating how much memory is desired in the machine. A…

Flags: `--activation-policy`, `--active-directory-dns-servers`, `--active-directory-domain`, `--active-directory-mode`, `--active-directory-organizational-unit`, `--active-directory-secret-manager-key`, `--allowed-psc-projects`, `--assign-ip`, `--async`, `--audit-bucket-path`, `--audit-retention-interval`, `--audit-upload-interval`, `--authorized-networks`, `--auto-scale-disable-scale-in`, `--auto-scale-enabled`, `--auto-scale-in-cooldown-seconds`, `--auto-scale-max-node-count`, `--auto-scale-min-node-count`, `--auto-scale-out-cooldown-seconds`, `--auto-scale-target-metrics` (+87 more: `--help`)
