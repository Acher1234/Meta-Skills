# `gcloud container attached operations`

Manage Anthos Multi-Cloud long running operations for Attached clusters. Back to [index](index.md).

### `describe`

Describe an operation.

```bash
gcloud container attached operations describe OPERATION_ID
gcloud container attached operations describe OPERATION_ID --location=us-west1
```

- `--location`: Google Cloud location for the operation. To set the `location` attribute: *…

### `list`

List operations.

```bash
gcloud container attached operations list
gcloud container attached operations list --location=us-west1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `wait`

Wait for an operation to complete.

```bash
gcloud container attached operations wait OPERATION_ID
gcloud container attached operations wait OPERATION_ID --location=us-west1
```

- `--location`: Google Cloud location for the operation. To set the `location` attribute: *…
