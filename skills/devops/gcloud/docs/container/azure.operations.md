# `gcloud container azure operations`

*(DEPRECATED)* Manage Anthos Multi-Cloud long running operations for Azure. Back to [index](index.md).

### `cancel`  ⚠️ write

*(DEPRECATED)* Cancel an operation.

```bash
gcloud container azure operations cancel OPERATION_ID
gcloud container azure operations cancel OPERATION_ID --location=us-west1
```

- `--location`: Google Cloud location for the operation. To set the `location` attribute: *…

### `describe`

*(DEPRECATED)* Describe an operation.

```bash
gcloud container azure operations describe OPERATION_ID
gcloud container azure operations describe OPERATION_ID --location=us-west1
```

- `--location`: Google Cloud location for the operation. To set the `location` attribute: *…

### `list`

*(DEPRECATED)* List operations.

```bash
gcloud container azure operations list
gcloud container azure operations list --location=us-west1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `wait`

*(DEPRECATED)* Wait for an operation to complete.

```bash
gcloud container azure operations wait OPERATION_ID
gcloud container azure operations wait OPERATION_ID --location=us-west1
```

- `--location`: Google Cloud location for the operation. To set the `location` attribute: *…
