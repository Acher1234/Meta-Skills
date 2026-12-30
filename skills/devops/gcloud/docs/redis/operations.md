# `gcloud redis operations`

Manage Cloud Memorystore Redis operations. Back to [index](index.md).

### `cancel`  ⚠️ write

Cancel a Memorystore Redis import or export operation.

```bash
gcloud redis operations cancel OPERATION
gcloud redis operations cancel my-redis-operation
```

- `--region`: The name of the Redis region of the operation. Overrides the default…

### `describe`

Show metadata for a Memorystore Redis operation.

```bash
gcloud redis operations describe OPERATION
gcloud redis operations describe my-redis-operation
```

- `--region`: The name of the Redis region of the operation. Overrides the default…

### `list`

List Memorystore Redis operations.

```bash
gcloud redis operations list
gcloud redis operations list --limit=5
```

- `--region`: ID of the region or fully qualified identifier for the region. To set the…
- `--limit`: Maximum number of resources to list. The default is *unlimited*. This flag…

Flags: `--filter`, `--page-size`, `--sort-by`, `--uri`
