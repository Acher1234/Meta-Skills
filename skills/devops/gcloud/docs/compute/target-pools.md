# `gcloud compute target-pools`

Control Compute Engine target pools for network load balancing. Back to [index](index.md).

### `add-health-checks`  ⚠️ write

Add a legacy HTTP health check to a target pool.

```bash
gcloud compute target-pools add-health-checks NAME --http-health-check
```

- `--http-health-check`: Specifies an HTTP health check object to add to the target pool.
- `--region`: Region of the target pool to add health checks to. If not specified, you might…

### `add-instances`  ⚠️ write

Add instances to a target pool.

```bash
gcloud compute target-pools add-instances NAME --instances
```

- `--instances`: Specifies a list of instances to add to the target pool.
- `--region`: Region of the target pool to operate on. If not specified, it will be set to…
- `--zone`: Zone of the instances to add to the target pool. DEPRECATED, use…

Flags: `--instances-zone`

### `create`  ⚠️ write

Define a load-balanced pool of virtual machine instances.

```bash
gcloud compute target-pools create NAME
```

- `--region`: Region of the target pool to create. If not specified, you might be prompted…

Flags: `--backup-pool`, `--description`, `--failover-ratio`, `--health-check`, `--http-health-check`, `--session-affinity`

### `delete`  ⚠️ write

Delete target pools.

```bash
gcloud compute target-pools delete NAME …
```

- `--region`: Region of the target pools to delete. If not specified, you might be prompted…

### `describe`

Describe a Compute Engine target pool.

```bash
gcloud compute target-pools describe NAME
```

- `--region`: Region of the target pool to describe. If not specified, you might be prompted…

### `get-health`

Get the health of instances in a target pool.

```bash
gcloud compute target-pools get-health NAME
```

- `--region`: Region of the target pool to get health information for. If not specified, you…

### `list`

List Google Compute Engine target pools.

```bash
gcloud compute target-pools list [NAME …]
gcloud compute target-pools list
gcloud compute target-pools list --uri
```

- `--uri`: Print a list of resource URIs instead of the default output, and change the…

Flags: `--filter`, `--limit`, `--page-size`, `--regexp`, `--regions`, `--sort-by`

### `remove-health-checks`  ⚠️ write

Remove an HTTP health check from a target pool.

```bash
gcloud compute target-pools remove-health-checks NAME --http-health-check
```

- `--http-health-check`: Specifies an HTTP health check object to remove from the target pool.
- `--region`: Region of the target pool to remove health checks from. If not specified, you…

### `remove-instances`  ⚠️ write

Remove instances from a target pool.

```bash
gcloud compute target-pools remove-instances NAME --instances
```

- `--instances`: Specifies a list of instances to remove from the target pool.
- `--region`: Region of the target pool to operate on. If not specified, it will be set to…
- `--zone`: Zone of the instances to remove from the target pool. DEPRECATED, use…

Flags: `--instances-zone`

### `set-backup`  ⚠️ write

Set a backup pool for a target pool.

```bash
gcloud compute target-pools set-backup NAME (--backup-pool \| --no-backup-pool)
```

- `--backup-pool`: Name of the target pool that will serve as backup.
- `--no-backup-pool`: If set, removes the currently configured backup target pool and disables…
- `--region`: Region of the target pool to set a backup pool for. If not specified, you…

Flags: `--failover-ratio`

### `update`  ⚠️ write

Update a Compute Engine target pool.

```bash
gcloud compute target-pools update NAME
```

- `--region`: Region of the target pool to update. If not specified, you might be prompted…

Flags: `--security-policy`, `--security-policy-region`
