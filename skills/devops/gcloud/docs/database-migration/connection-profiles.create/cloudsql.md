# `gcloud database-migration connection-profiles create`

Create Database Migration Service connection profiles. Back to [connection-profiles.create](../connection-profiles.create.md).

### `cloudsql`  ⚠️ write

Create a Database Migration Service connection profile for Cloud SQL.

```bash
gcloud database-migration connection-profiles create cloudsql CONNECTION_PROFILE (--database-version \| --database-version-name) --source-id --tier
gcloud database-migration connection-profiles create cloudsql my-profile --region=us-central1 --database-version=MYSQL_5_6 --source-id=cp1 --tier=db-n1-standard-1
gcloud database-migration connection-profiles create cloudsql my-profile --region=us-central1 --database-version=POSTGRES_10 --source-id=cp1 --tier=db-custom-1-3840 --zone=us-central1-a
```

- `--database-version-name`: Database version name (e.g. POSTGRES_15)
- `--database-version`: Database engine type and version. _DATABASE_VERSION_ must be one of:…
- `--source-id`: ID of the connection_profile or fully qualified identifier for the…
- `--tier`: Tier (or machine type) for this instance, for example: `db-n1-standard-1`…
- `--region`: The Cloud region for the connection_profile. To set the `region` attribute: *…

Flags: `--activation-policy`, `--allocated-ip-range`, `--authorized-networks`, `--auto-storage-increase`, `--availability-type`, `--cmek-key`, `--cmek-keyring`, `--cmek-project`, `--data-disk-size`, `--data-disk-type`, `--database-flags`, `--display-name`, `--edition`, `--enable-ip-v4`, `--endpoint-mode`, `--labels`, `--private-network`, `--provider`, `--require-ssl`, `--role` (+6 more: `--help`)
