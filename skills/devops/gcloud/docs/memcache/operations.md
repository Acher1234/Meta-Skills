# `gcloud memcache operations`

Manage Cloud Memorystore Memcached operations. Back to [index](index.md).

### `delete`  ⚠️ write

Delete a Memorystore Memcached operation.

```bash
gcloud memcache operations delete OPERATION
gcloud memcache operations delete my-memcache-operation --region=us-central1
```

- `--region`: The name of the Memcached region of the operation. Overrides the default…

### `describe`

Display metadata for a Memorystore Memcached operation.

```bash
gcloud memcache operations describe OPERATION
gcloud memcache operations describe my-memcache-operation --region=us-central1
```

- `--region`: The name of the Memcached region of the operation. Overrides the default…

### `list`

List Memorystore Memcached operations.

```bash
gcloud memcache operations list
gcloud memcache operations list --region=us-central1
gcloud memcache operations list --limit=5 --region=us-central1
```

- `--region`: ID of the region or fully qualified identifier for the region. To set the…
- `--limit`: Maximum number of resources to list. The default is *unlimited*. This flag…

Flags: `--filter`, `--page-size`, `--sort-by`, `--uri`
