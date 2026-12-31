# `gcloud storage operations`

Manage storage operations. Back to [index](index.md).

### `cancel`  ⚠️ write

Cancel a storage operation.

```bash
gcloud storage operations cancel OPERATION_NAME
gcloud storage operations cancel projects/_/buckets/my-bucket/operations/C894F35J
```

### `describe`

Get configuration and latest storage operation details.

```bash
gcloud storage operations describe OPERATION_NAME
gcloud storage operations describe projects/_/buckets/my-bucket/operations/C894F35J
```

### `list`

List storage operations.

```bash
gcloud storage operations list PARENT_RESOURCE_NAME
gcloud storage operations list projects/_/buckets/my-bucket
gcloud storage operations list projects/_/buckets/my-bucket --format=json
```

Flags: `--filter`, `--limit`, `--page-size`, `--server-filter`, `--sort-by`
