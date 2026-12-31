# `gcloud composer operations`

Manage Cloud Composer operations. Back to [index](index.md).

### `delete`  ⚠️ write

Delete one or more completed Cloud Composer operations.

```bash
gcloud composer operations delete OPERATIONS …
gcloud composer operations delete operation-1
```

- `--location`: Compute Engine region in which to create the operations. To set the `location`…

### `describe`

Get details about an asynchronous operation.

```bash
gcloud composer operations describe OPERATION
gcloud composer operations describe operation-1
```

- `--location`: Compute Engine region in which to create the operation. To set the `location`…

### `list`

Lists environment operations.

```bash
gcloud composer operations list
gcloud composer operations list --locations=us-central1,europe-west3
```

- `--locations`: IDs of the locations or fully qualified identifiers for the locations. To set…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `wait`

Wait for asynchronous operation to complete.

```bash
gcloud composer operations wait OPERATION
gcloud composer operations wait operation-1 --location=us-central1
```

- `--location`: Compute Engine region in which to create the operation. To set the `location`…
