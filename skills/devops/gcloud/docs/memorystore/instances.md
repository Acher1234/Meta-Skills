# `gcloud memorystore instances`

Manage Instance resources. Back to [index](index.md).

### `backup`  ⚠️ write

backup instances.

```bash
gcloud memorystore instances backup INSTANCE
gcloud memorystore instances backup
```

- `--location`: The location id of the instance resource. To set the `location` attribute: *…

Flags: `--async`, `--backup-id`, `--ttl`

### `create`  ⚠️ write

Create a Memorystore instance.

```bash
gcloud memorystore instances create INSTANCE
gcloud memorystore instances create my-instance --project=my-project --location=us-central1 --shard-count=3
gcloud memorystore instances create my-instance --project=my-project --location=us-central1 --shard-count=3
```

- `--location`: For resources [instance, acl-policy, kms-key, primary-instance,…
- `--shard-count`: Number of shards for the instance.

Flags: `--acl-policy`, `--aof-config-append-fsync`, `--async`, `--async-instance-endpoints-deletion-enabled`, `--authorization-mode`, `--automated-backup-config-mode`, `--automated-backup-config-retention`, `--cross-instance-replication-config-role`, `--cross-instance-replication-config-secondary-instances`, `--deletion-protection-enabled`, `--endpoints`, `--engine-configs`, `--engine-version`, `--fixed-frequency-schedule-start-time-hours`, `--fixed-frequency-schedule-start-time-minutes`, `--fixed-frequency-schedule-start-time-nanos`, `--fixed-frequency-schedule-start-time-seconds`, `--gcs-source-uris`, `--key-ring`, `--kms-key` (+21 more: `--help`)

### `create-token-auth-user`  ⚠️ write

create token auth user for a Memorystore instance.

```bash
gcloud memorystore instances create-token-auth-user INSTANCE --token-auth-user
gcloud memorystore instances create-token-auth-user
```

- `--token-auth-user`: The name of the token auth user to create.
- `--location`: The location id of the instance resource. To set the `location` attribute: *…

Flags: `--async`

### `delete`  ⚠️ write

Delete a Memorystore instance.

```bash
gcloud memorystore instances delete INSTANCE
gcloud memorystore instances delete my-instance --project=my-project --location=us-central1
```

- `--location`: The location id of the instance resource. To set the `location` attribute: *…

Flags: `--async`, `--request-id`

### `describe`

Get details of a Memorystore instance.

```bash
gcloud memorystore instances describe INSTANCE
gcloud memorystore instances describe my-instance --project=my-project --location=us-central1
```

- `--location`: The location id of the instance resource. To set the `location` attribute: *…

### `finish-migration`  ⚠️ write

Finish migration for a Memorystore instance.

```bash
gcloud memorystore instances finish-migration INSTANCE
gcloud memorystore instances finish-migration my-instance --project=my-project --location=us-central1
```

- `--location`: The location id of the instance resource. To set the `location` attribute: *…

Flags: `--async`, `--force`

### `get-certificate-authority`

Get certificate authority details of a Memorystore instance.

```bash
gcloud memorystore instances get-certificate-authority INSTANCE
gcloud memorystore instances get-certificate-authority my-instance --project=my-project --location=us-central1
```

- `--location`: The location ID of the instance resource. To set the `location` attribute: *…

### `get-shared-regional-certificate-authority`

Get the shared regional CA certificate bundle for Memorystore.

```bash
gcloud memorystore instances get-shared-regional-certificate-authority --location
gcloud memorystore instances get-shared-regional-certificate-authority
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

### `list`

List all Memorystore instances in a specified project and location.

```bash
gcloud memorystore instances list --location
gcloud memorystore instances list --project=my-project --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `reschedule-maintenance`  ⚠️ write

Reschedule maintenance window for an instance.

```bash
gcloud memorystore instances reschedule-maintenance INSTANCE --reschedule-type
```

- `--reschedule-type`: If reschedule type is SPECIFIC_TIME, schedule_time must be set.…
- `--location`: The location id of the instance resource. To set the `location` attribute: *…

Flags: `--async`, `--schedule-time`

### `start-migration`  ⚠️ write

Start migration for a Memorystore instance.

```bash
gcloud memorystore instances start-migration INSTANCE --self-managed-source-ip-address --self-managed-source-network-attachment --self-managed-source-port
gcloud memorystore instances start-migration my-instance --project=my-project --location=us-central1
```

- `--self-managed-source-ip-address`: The IP address of the source instance. This IP address should be a stable IP…
- `--self-managed-source-network-attachment`: The resource name of the Private Service Connect Network Attachment used to…
- `--self-managed-source-port`: The port of the source instance. This port should be a stable port that can be…
- `--location`: The location id of the instance resource. To set the `location` attribute: *…

Flags: `--async`

### `update`  ⚠️ write

Update the configuration of a Memorystore instance.

```bash
gcloud memorystore instances update INSTANCE
gcloud memorystore instances update `my-instance` --project=my-project --location=us-central1 --shard-count=6
gcloud memorystore instances update `my-instance` --project=my-project --location=us-central1
```

- `--location`: For resources [instance, acl-policy, kms-key, primary-instance], provides…
- `--shard-count`: Number of shards for the instance.

Flags: `--acl-policy`, `--aof-config-append-fsync`, `--async`, `--async-instance-endpoints-deletion-enabled`, `--authorization-mode`, `--automated-backup-config-mode`, `--automated-backup-config-retention`, `--cross-instance-replication-config-role`, `--cross-instance-replication-config-secondary-instances`, `--deletion-protection-enabled`, `--endpoints`, `--engine-configs`, `--engine-version`, `--fixed-frequency-schedule-start-time-hours`, `--fixed-frequency-schedule-start-time-minutes`, `--fixed-frequency-schedule-start-time-nanos`, `--fixed-frequency-schedule-start-time-seconds`, `--key-ring`, `--kms-key`, `--labels` (+35 more: `--help`)
