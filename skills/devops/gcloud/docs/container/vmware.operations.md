# `gcloud container vmware operations`

Manage Anthos on VMware long running operations. Back to [index](index.md).

### `describe`

Describe an operation.

```bash
gcloud container vmware operations describe OPERATION_ID
gcloud container vmware operations describe OPERATION_ID --location=us-west1
```

- `--location`: Google Cloud location for the operation. To set the `location` attribute: *…

### `list`

List operations.

```bash
gcloud container vmware operations list
gcloud container vmware operations list --location=us-west1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `wait`

Poll an operation for completion.

```bash
gcloud container vmware operations wait OPERATION_ID
gcloud container vmware operations wait OPERATION_ID --location=us-west1
```

- `--location`: Google Cloud location for the operation. To set the `location` attribute: *…
