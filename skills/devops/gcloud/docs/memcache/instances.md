# `gcloud memcache instances`

Manage Cloud Memorystore Memcached instances. Back to [index](index.md).

### `apply-parameters`  ⚠️ write

Apply parameter update to nodes in a Memorystore Memcached instance.

```bash
gcloud memcache instances apply-parameters INSTANCE (--apply-all \| --node-ids)
gcloud memcache instances apply-parameters my-memcache-instance --node-ids=node-1,node-2 --region=us-central1
gcloud memcache instances apply-parameters my-memcache-instance --apply-all --region=us-central1
```

- `--node-ids`: Nodes on which to apply the parameter update.
- `--apply-all`: Apply the parameter update onto all nodes.
- `--region`: The name of the Memcached region of the instance. Overrides the default…

Flags: `--async`

### `create`  ⚠️ write

Create a Memorystore Memcached instance.

```bash
gcloud memcache instances create INSTANCE --node-count --node-cpu --node-memory
gcloud memcache instances create my-memcache-instance --region=us-central1 --node-count=3 --node-cpu=2 --node-memory=2GB
```

- `--node-count`: Number of memcache nodes in this instance. Valid values range from 1 to 20.
- `--node-cpu`: Number of cpus per node in this instance. Valid values are 1 or even number…
- `--node-memory`: Amount of memory allocated per node in this instance. The value must be a…
- `--region`: The name of the Memcached region of the instance. Overrides the default…

Flags: `--async`, `--authorized-network`, `--display-name`, `--labels`, `--maintenance-window-day`, `--maintenance-window-duration`, `--maintenance-window-start-time`, `--memcached-version`, `--parameters`, `--reserved-ip-range-id`, `--tags`, `--zones`

### `delete`  ⚠️ write

Delete a Memorystore Memcached instance.

```bash
gcloud memcache instances delete INSTANCE
gcloud memcache instances delete my-memcache-instance --region=us-central1
```

- `--region`: The name of the Memcached region of the instance. Overrides the default…

Flags: `--async`

### `describe`

Display metadata for a Memorystore Memcached instance.

```bash
gcloud memcache instances describe INSTANCE
gcloud memcache instances describe my-memcache-instance --region=us-central1
```

- `--region`: The name of the Memcached region of the instance. Overrides the default…

### `list`

List Memorystore Memcached instances.

```bash
gcloud memcache instances list
gcloud memcache instances list --region=us-central1
gcloud memcache instances list --limit=5 --region=us-central1
```

- `--region`: ID of the region or fully qualified identifier for the region. To set the…
- `--limit`: Maximum number of resources to list. The default is *unlimited*. This flag…

Flags: `--filter`, `--page-size`, `--sort-by`, `--uri`

### `reschedule-maintenance`  ⚠️ write

Reschedule maintenance window for a Memcache instance.

```bash
gcloud memcache instances reschedule-maintenance INSTANCE --reschedule-type
gcloud memcache instances reschedule-maintenance my-memcache-instance --region=us-central1 --reschedule-type=next-available-window
```

- `--reschedule-type`: Reschedule type to use for the reschedule maintenance window.…
- `--region`: The name of the Memcached region of the instance. Overrides the default…

Flags: `--async`, `--schedule-time`

### `update`  ⚠️ write

Update a Memorystore Memcached instance.

```bash
gcloud memcache instances update INSTANCE (--parameters)
gcloud memcache instances update my-memcache-instance --node-count=3 --region=us-central1
gcloud memcache instances update my-memcache-instance --parameters="protocol=ascii,track-sizes=true" --region=us-central1
```

- `--parameters`: User defined parameters to apply to the memcached process on each node.…
- `--region`: The name of the Memcached region of the instance. Overrides the default…
- `--node-count`: Number of memcache nodes in this instance. Valid values range from 1 to 20.

Flags: `--async`, `--display-name`, `--labels`, `--maintenance-version`, `--maintenance-window-any`, `--maintenance-window-day`, `--maintenance-window-duration`, `--maintenance-window-start-time`

### `upgrade`  ⚠️ write

Upgrade memcache instance to a newer memcached version.

```bash
gcloud memcache instances upgrade INSTANCE --memcached-version
gcloud memcache instances upgrade my-memcache-instance --region=us-central1 --memcached-version="1.6.15"
```

- `--memcached-version`: Memcached engine version to which instance should be upgraded to.…
- `--region`: The name of the Memcached region of the instance. Overrides the default…

Flags: `--async`
