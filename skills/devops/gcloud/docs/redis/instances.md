# `gcloud redis instances`

Manage Cloud Memorystore Redis instances. Back to [index](index.md).

### `create`  ⚠️ write

Create a Memorystore Redis instance.

```bash
gcloud redis instances create INSTANCE
gcloud redis instances create my-redis-instance --region=us-central1 --size=5
```

- `--zone`: The zone of the Redis instance. If not provided the service will pick a random…
- `--region`: The name of the Redis region of the instance. Overrides the default…
- `--size`: The memory size of the instance in GiB. If not provided, size of 1 GiB will be…

Flags: `--alternative-zone`, `--async`, `--connect-mode`, `--customer-managed-key`, `--display-name`, `--enable-auth`, `--labels`, `--maintenance-window-day`, `--maintenance-window-hour`, `--network`, `--persistence-mode`, `--rdb-snapshot-period`, `--rdb-snapshot-start-time`, `--read-replicas-mode`, `--redis-config`, `--redis-version`, `--replica-count`, `--reserved-ip-range`, `--tags`, `--tier` (+1 more: `--help`)

### `delete`  ⚠️ write

Delete a Redis instance.

```bash
gcloud redis instances delete INSTANCE
gcloud redis instances delete my-redis-instance
```

- `--region`: The name of the Redis region of the instance. Overrides the default…

Flags: `--async`

### `describe`

Show metadata for a Memorystore Redis instance.

```bash
gcloud redis instances describe INSTANCE
gcloud redis instances describe my-redis-instance
```

- `--region`: The name of the Redis region of the instance. Overrides the default…

### `export`

Export data from a Memorystore Redis instance to Google Cloud Storage.

```bash
gcloud redis instances export DESTINATION INSTANCE
gcloud redis instances export gs://my-bucket/my-redis-instance.rdb my-redis-instance --region=us-central1
```

- `--region`: The name of the Redis region of the instance. Overrides the default…

Flags: `--async`

### `failover`  ⚠️ write

Failover a standard tier Cloud Memorystore for Redis instance from the master node to its replica.

```bash
gcloud redis instances failover INSTANCE
gcloud redis instances failover my-redis-instance --region=us-central1
gcloud redis instances failover my-redis-instance --region=us-central1 --data-protection-mode=force-data-loss
```

- `--region`: The name of the Redis region of the instance. Overrides the default…
- `--data-protection-mode`: Data protection mode to use for the failover. If not specified, defaults to…

Flags: `--async`

### `get-auth-string`

Show AUTH string for a Memorystore Redis instance.

```bash
gcloud redis instances get-auth-string INSTANCE
gcloud redis instances get-auth-string my-redis-instance
```

- `--region`: The name of the Redis region of the instance. Overrides the default…

### `import`  ⚠️ write

Import data to a Memorystore Redis instance from Google Cloud Storage.

```bash
gcloud redis instances import SOURCE INSTANCE
gcloud redis instances import gs://my-bucket/my-redis-instance.rdb my-redis-instance --region=us-central1
```

- `--region`: The name of the Redis region of the instance. Overrides the default…

Flags: `--async`

### `list`

List Memorystore Redis instances.

```bash
gcloud redis instances list
gcloud redis instances list --limit=5
```

- `--region`: ID of the region or fully qualified identifier for the region. To set the…
- `--limit`: Maximum number of resources to list. The default is *unlimited*. This flag…

Flags: `--filter`, `--page-size`, `--sort-by`, `--uri`

### `reschedule-maintenance`  ⚠️ write

Reschedule maintenance window for a Redis instance.

```bash
gcloud redis instances reschedule-maintenance INSTANCE --reschedule-type
gcloud redis instances reschedule-maintenance my-redis-instance --region=us-central1 --reschedule-type=next-available-window
```

- `--reschedule-type`: Reschedule type to use for the reschedule maintenance window. Reschedule Type…
- `--region`: The name of the Redis region of the instance. Overrides the default…

Flags: `--async`, `--schedule-time`

### `update`  ⚠️ write

Update Memorystore Redis instances.

```bash
gcloud redis instances update INSTANCE
gcloud redis instances update my-redis-instance --display-name="Cache for Foo Service" --update-labels=env=test,service=foo
```

- `--region`: The name of the Redis region of the instance. Overrides the default…
- `--display-name`: A human-readable name for the instance.
- `--update-labels`: List of label KEY=VALUE pairs to update. If a label exists, its value is…

Flags: `--async`, `--enable-auth`, `--maintenance-version`, `--maintenance-window-any`, `--maintenance-window-day`, `--maintenance-window-hour`, `--persistence-mode`, `--rdb-snapshot-period`, `--rdb-snapshot-start-time`, `--read-replicas-mode`, `--replica-count`, `--secondary-ip-range`, `--size` (+4 more: `--help`)

### `upgrade`  ⚠️ write

Upgrade a Memorystore for Redis instance to a specified Redis version.

```bash
gcloud redis instances upgrade INSTANCE --redis-version
gcloud redis instances upgrade my-redis-instance --region=us-central1 --redis-version=redis_4_0
```

- `--redis-version`: Target version of Redis software. _VERSION_ must be one of: *redis_4_0*:::…
- `--region`: The name of the Redis region of the instance. Overrides the default…

Flags: `--async`
