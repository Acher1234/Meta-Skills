# `gcloud metastore operations`

Manage Dataproc Metastore operations. Back to [index](index.md).

### `cancel`  ⚠️ write

Cancel a Dataproc Metastore operation.

```bash
gcloud metastore operations cancel OPERATION
gcloud metastore operations cancel operation-1 --location=us-central1
```

- `--location`: Location to which the operation belongs. To set the `location` attribute: *…

### `delete`  ⚠️ write

Delete one or more completed Dataproc Metastore operations.

```bash
gcloud metastore operations delete OPERATIONS …
gcloud metastore operations delete operation-1 --location=us-central1
gcloud metastore operations delete operation-1 operation-2 --location=us-central1
```

- `--location`: Location to which the operations belongs. To set the `location` attribute: *…

### `describe`

Show metadata for a Dataproc Metastore operation.

```bash
gcloud metastore operations describe OPERATION
gcloud metastore operations describe my-operation
```

- `--location`: The location of the Dataproc Metastore service. If not specified, will use…

### `list`

List Dataproc Metastore operations.

```bash
gcloud metastore operations list
gcloud metastore operations list --location=us-central1 --limit=5
gcloud metastore operations list --location=-
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--limit`: Maximum number of resources to list. The default is *unlimited*. This flag…

Flags: `--filter`, `--page-size`, `--sort-by`, `--uri`

### `wait`

Poll a long-running Dataproc Metastore operation until it completes.

```bash
gcloud metastore operations wait OPERATION
gcloud metastore operations wait my-operation
```

- `--location`: The location of the Dataproc Metastore service. If not specified, will use…
