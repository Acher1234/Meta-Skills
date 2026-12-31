# `gcloud database-migration connection-profiles create`

Create Database Migration Service connection profiles. Back to [connection-profiles.create](../connection-profiles.create.md).

### `alloydb`  ⚠️ write

Create a Database Migration Service connection profile for AlloyDB.

```bash
gcloud database-migration connection-profiles create alloydb CONNECTION_PROFILE --cpu-count --password --primary-id
gcloud database-migration connection-profiles create alloydb my-profile --region=us-central1 --password=my_password --primary-id=my-primary --cpu-count=2
```

- `--password`: Initial password for the 'postgres' user.
- `--primary-id`: The ID of the primary instance for this AlloyDB cluster.
- `--cpu-count`: Whole number value indicating how many vCPUs the machine should contain. Each…
- `--region`: The Cloud region for the connection_profile. To set the `region` attribute: *…

Flags: `--authorized-network-cidr-ranges`, `--cluster-labels`, `--database-flags`, `--database-version`, `--display-name`, `--enable-outbound-public-ip`, `--enable-public-ip`, `--endpoint-mode`, `--kms-key`, `--kms-keyring`, `--kms-project`, `--labels`, `--machine-type`, `--network`, `--primary-labels`, `--role` (+1 more: `--help`)
