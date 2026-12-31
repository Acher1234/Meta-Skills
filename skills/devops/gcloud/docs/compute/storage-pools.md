# `gcloud compute storage-pools`

Read and manipulate storage pools. Back to [index](index.md).

### `create`  ⚠️ write

Create a storage pool.

```bash
gcloud compute storage-pools create STORAGE_POOL --provisioned-capacity --storage-pool-type
gcloud compute storage-pools create my-storage-pool --storage-pool-type=hyperdisk-throughput --provisioned-capacity=10TB --provisioned-throughput=200
```

- `--storage-pool-type`: ID of the storage pool type or fully qualified identifier for the storage pool…
- `--provisioned-capacity`: Total storage capacity provisioned for the storage pool, specified as an…
- `--zone`: For resources [storage-pool-type, storage_pool], provides fallback value for…
- `--provisioned-throughput`: Throughput in MB/s with which to provision the pool.

Flags: `--async`, `--capacity-provisioning-type`, `--description`, `--performance-provisioning-type`, `--provisioned-iops`, `--resource-manager-tags`

### `delete`  ⚠️ write

Delete a storage pool.

```bash
gcloud compute storage-pools delete STORAGE_POOL
gcloud compute storage-pools delete my-storage-pool
```

- `--zone`: The name of the Google Compute Engine zone. To set the `zone` attribute: *…

Flags: `--async`

### `describe`

Describe a storage pool.

```bash
gcloud compute storage-pools describe STORAGE_POOL
gcloud compute storage-pools describe my-storage-pool
```

- `--zone`: The name of the Google Compute Engine zone. To set the `zone` attribute: *…

### `get-iam-policy`

Get the IAM policy of a storage pool.

```bash
gcloud compute storage-pools get-iam-policy STORAGE_POOL
gcloud compute storage-pools get-iam-policy my-storage-pool
```

- `--zone`: The name of the Google Compute Engine zone. To set the `zone` attribute: *…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

View storage pools.

```bash
gcloud compute storage-pools list
gcloud compute storage-pools list
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list-disks`

View the disks that are in a storage pool.

```bash
gcloud compute storage-pools list-disks STORAGE_POOL
gcloud compute storage-pools list-disks my-storage-pool
```

- `--zone`: The name of the Google Compute Engine zone. To set the `zone` attribute: *…

### `set-iam-policy`  ⚠️ write

Set the IAM policy of the given storage pool.

```bash
gcloud compute storage-pools set-iam-policy STORAGE_POOL POLICY_FILE
gcloud compute storage-pools set-iam-policy my-storage-pool policy.json
```

- `--zone`: The name of the Google Compute Engine zone. To set the `zone` attribute: *…

### `update`  ⚠️ write

Update a storage pool.

```bash
gcloud compute storage-pools update STORAGE_POOL
gcloud compute storage-pools update my-storage-pool --provisioned-capacity=20TB
```

- `--zone`: The name of the Google Compute Engine zone. To set the `zone` attribute: *…
- `--provisioned-capacity`: Total provisioned storage capacity for the storage pool, specified as an…

Flags: `--async`, `--description`, `--exapool-capacity-optimized-capacity`, `--exapool-read-optimized-capacity`, `--exapool-write-optimized-capacity`, `--provisioned-iops`, `--provisioned-throughput`
