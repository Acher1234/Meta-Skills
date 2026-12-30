# `gcloud memorystore operations`

Manage Memorystore operations. Back to [index](index.md).

### `cancel`  ⚠️ write

Cancel a Memorystore operation.

```bash
gcloud memorystore operations cancel OPERATION
gcloud memorystore operations cancel my-operation --project=my-project --location=us-central1
```

- `--location`: The location ID of the operation resource. To set the `location` attribute: *…

### `delete`  ⚠️ write

Delete a Memorystore operation.

```bash
gcloud memorystore operations delete OPERATION
gcloud memorystore operations delete my-operation --project=my-project --location=us-central1
```

- `--location`: The location ID of the operation resource. To set the `location` attribute: *…

### `describe`

Describe a Memorystore operation.

```bash
gcloud memorystore operations describe OPERATION
gcloud memorystore operations describe my-operation --project=my-project --location=us-central1
```

- `--location`: The location ID of the operation resource. To set the `location` attribute: *…

### `list`

List Memorystore operations.

```bash
gcloud memorystore operations list --location
gcloud memorystore operations list --project=my-project --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
