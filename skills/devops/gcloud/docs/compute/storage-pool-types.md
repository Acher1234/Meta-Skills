# `gcloud compute storage-pool-types`

Read storage pool types. Back to [index](index.md).

### `describe`

Describe a storage pool type.

```bash
gcloud compute storage-pool-types describe STORAGE_POOL_TYPE
gcloud compute storage-pool-types describe my-storage-pool
```

- `--zone`: The name of the Google Compute Engine zone. To set the `zone` attribute: *…

### `list`

View storage pools types.

```bash
gcloud compute storage-pool-types list
gcloud compute storage-pool-types list
gcloud compute storage-pool-types list --filter="zone ~ us"
```

- `--filter`: Apply a Boolean filter _EXPRESSION_ to each resource item to be listed. If the…

Flags: `--limit`, `--page-size`, `--sort-by`
