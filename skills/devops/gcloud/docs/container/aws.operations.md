# `gcloud container aws operations`

*(DEPRECATED)* Manage Anthos Multi-Cloud long running operations for AWS. Back to [index](index.md).

### `cancel`  ⚠️ write

*(DEPRECATED)* Cancel an operation.

```bash
gcloud container aws operations cancel OPERATION_ID
gcloud container aws operations cancel OPERATION_ID --location=us-west1
```

- `--location`: Google Cloud location for the operation. To set the `location` attribute: *…

### `describe`

*(DEPRECATED)* Describe an operation.

```bash
gcloud container aws operations describe OPERATION_ID
gcloud container aws operations describe OPERATION_ID --location=us-west1
```

- `--location`: Google Cloud location for the operation. To set the `location` attribute: *…

### `list`

*(DEPRECATED)* List operations.

```bash
gcloud container aws operations list
gcloud container aws operations list --location=us-west1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `wait`

*(DEPRECATED)* Wait for an operation to complete.

```bash
gcloud container aws operations wait OPERATION_ID
gcloud container aws operations wait OPERATION_ID --location=us-west1
```

- `--location`: Google Cloud location for the operation. To set the `location` attribute: *…
