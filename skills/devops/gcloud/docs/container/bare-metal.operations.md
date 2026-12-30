# `gcloud container bare-metal operations`

Manage Anthos on bare metal long running operations. Back to [index](index.md).

### `describe`

Describe an operation.

```bash
gcloud container bare-metal operations describe OPERATION_ID
gcloud container bare-metal operations describe OPERATION_ID --location=us-west1
```

- `--location`: Google Cloud location for the operation. To set the `location` attribute: *…

### `list`

List operations.

```bash
gcloud container bare-metal operations list
gcloud container bare-metal operations list --location=us-west1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `wait`

Poll an operation for completion.

```bash
gcloud container bare-metal operations wait OPERATION_ID
gcloud container bare-metal operations wait OPERATION_ID --location=us-west1
```

- `--location`: Google Cloud location for the operation. To set the `location` attribute: *…
