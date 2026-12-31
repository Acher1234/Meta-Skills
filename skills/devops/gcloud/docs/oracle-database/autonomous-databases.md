# `gcloud oracle-database autonomous-databases`

Manage Autonomous Database resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a new AutonomousDatabase.

```bash
gcloud oracle-database autonomous-databases create AUTONOMOUS_DATABASE
gcloud oracle-database autonomous-databases create my-instance --location=us-east4 --display-name="my instance" \
gcloud oracle-database autonomous-databases create my-instance --location=us-east4 --display-name="my instance" \
```

- `--location`: For resources [autonomous_database, encryption-key-kms, odb-network,…
- `--display-name`: The display name for the Autonomous Database. The name does not have to be…

Flags: `--admin-password`, `--admin-password-secret-version`, `--async`, `--cidr`, `--database`, `--encryption-key-kms`, `--encryption-key-provider`, `--key-ring`, `--labels`, `--network`, `--odb-network`, `--odb-subnet`, `--properties-allowlisted-ips`, `--properties-backup-retention-period-days`, `--properties-character-set`, `--properties-compute-count`, `--properties-cpu-core-count`, `--properties-customer-contacts`, `--properties-data-storage-size-gb`, `--properties-data-storage-size-tb` (+29 more: `--help`)

### `delete`  ⚠️ write

Delete an AutonomousDatabase.

```bash
gcloud oracle-database autonomous-databases delete AUTONOMOUS_DATABASE
gcloud oracle-database autonomous-databases delete my-instance --location=us-east4
```

- `--location`: The location id of the autonomousDatabase resource. To set the `location`…

Flags: `--async`, `--request-id`

### `describe`

Get details of an AutonomousDatabase.

```bash
gcloud oracle-database autonomous-databases describe AUTONOMOUS_DATABASE
gcloud oracle-database autonomous-databases describe my-instance --location=us-east4
```

- `--location`: The location id of the autonomousDatabase resource. To set the `location`…

### `failover`  ⚠️ write

Failovers a standby AutonomousDatabase to a new primary.

```bash
gcloud oracle-database autonomous-databases failover AUTONOMOUS_DATABASE
gcloud oracle-database autonomous-databases failover my-instance --location=us-east4 --peer-autonomous-database=projects/project-id/locations/us-west3/autonomousDatabases/my-peer-instance
```

- `--location`: For resources [autonomous_database, peer-autonomous-database], provides…
- `--peer-autonomous-database`: ID of the autonomousDatabase or fully qualified identifier for the…

Flags: `--async`

### `generate-wallet`  ⚠️ write

Generate wallet for an AutonomousDatabase.

```bash
gcloud oracle-database autonomous-databases generate-wallet AUTONOMOUS_DATABASE --password
gcloud oracle-database autonomous-databases generate-wallet my-instance --location=us-east4 --password=123Abpassword
```

- `--password`: The password used to encrypt the keys inside the wallet. The password must be…
- `--location`: The location id of the autonomousDatabase resource. To set the `location`…

Flags: `--is-regional`, `--type`

### `get-refreshable-clones`

Get refreshable clones for an AutonomousDatabase.

```bash
gcloud oracle-database autonomous-databases get-refreshable-clones AUTONOMOUS_DATABASE
gcloud oracle-database autonomous-databases get-refreshable-clones my-instance --location=us-east4
```

- `--location`: The location id of the autonomousDatabase resource. To set the `location`…

### `list`

List all AutonomousDatabases.

```bash
gcloud oracle-database autonomous-databases list --location
gcloud oracle-database autonomous-databases list --location=us-east4
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `refresh`  ⚠️ write

Refresh an AutonomousDatabase clone.

```bash
gcloud oracle-database autonomous-databases refresh AUTONOMOUS_DATABASE --refresh-cutoff-time
gcloud oracle-database autonomous-databases refresh my-instance --location=us-east4 --refresh-cutoff-time=2026-01-24T12:00:00Z
```

- `--refresh-cutoff-time`: The timestamp to which the Autonomous Database refreshable clone will be…
- `--location`: The location id of the autonomousDatabase resource. To set the `location`…

Flags: `--async`

### `restart`  ⚠️ write

Restarts an AutonomousDatabase.

```bash
gcloud oracle-database autonomous-databases restart AUTONOMOUS_DATABASE
gcloud oracle-database autonomous-databases restart my-instance --location=us-east4
```

- `--location`: The location id of the autonomousDatabase resource. To set the `location`…

Flags: `--async`

### `restore`  ⚠️ write

Restore an AutonomousDatabase.

```bash
gcloud oracle-database autonomous-databases restore AUTONOMOUS_DATABASE --restore-time
gcloud oracle-database autonomous-databases restore my-instance --location=us-east4 --restore-time=2024-05-01T00:00:00.000Z
```

- `--restore-time`: The time and date to restore the database to.
- `--location`: The location id of the autonomousDatabase resource. To set the `location`…

Flags: `--async`

### `start`  ⚠️ write

Starts an AutonomousDatabase.

```bash
gcloud oracle-database autonomous-databases start AUTONOMOUS_DATABASE
gcloud oracle-database autonomous-databases start my-instance --location=us-east4
```

- `--location`: The location id of the autonomousDatabase resource. To set the `location`…

Flags: `--async`

### `stop`  ⚠️ write

Stops an AutonomousDatabase.

```bash
gcloud oracle-database autonomous-databases stop AUTONOMOUS_DATABASE
gcloud oracle-database autonomous-databases stop my-instance --location=us-east4
```

- `--location`: The location id of the autonomousDatabase resource. To set the `location`…

Flags: `--async`

### `switchover`  ⚠️ write

Switchovers an AutonomousDatabase to a new primary.

```bash
gcloud oracle-database autonomous-databases switchover AUTONOMOUS_DATABASE
gcloud oracle-database autonomous-databases switchover my-instance --location=us-east4 --peer-autonomous-database=projects/project-id/locations/us-west3/autonomousDatabases/my-instance
gcloud oracle-database autonomous-databases switchover my-instance --location=us-east4
```

- `--location`: For resources [autonomous_database, peer-autonomous-database], provides…
- `--peer-autonomous-database`: ID of the autonomousDatabase or fully qualified identifier for the…

Flags: `--async`

### `update`  ⚠️ write

Update an AutonomousDatabase.

```bash
gcloud oracle-database autonomous-databases update AUTONOMOUS_DATABASE
gcloud oracle-database autonomous-databases update my-autonomous-database --location=us-east4 --encryption-key-provider=GOOGLE_MANAGED --encryption-key-kms=projects/project-id/locations/us-east4/keyRings/keyring/cryptoKeys/key
gcloud oracle-database autonomous-databases update my-instance --location=us-east4 --properties-local-data-guard-enabled=true --properties-local-adg-auto-failover-max-data-loss-limit-duration=0
```

- `--location`: For resources [autonomous_database, encryption-key-kms], provides fallback…
- `--encryption-key-provider`: The provider of the encryption key. _ENCRYPTION_KEY_PROVIDER_ must be one of:…
- `--encryption-key-kms`: ID of the cryptoKey or fully qualified identifier for the cryptoKey. To set…
- `--properties-local-data-guard-enabled`: Indicates whether the Autonomous Database has a local (in-region) standby…
- `--properties-local-adg-auto-failover-max-data-loss-limit-duration`: This field indicates the maximum data loss limit for an Autonomous Database,…

Flags: `--async`, `--key-ring`, `--labels`, `--properties-refreshable-clone`, `--request-id` (+5 more: `--help`)
