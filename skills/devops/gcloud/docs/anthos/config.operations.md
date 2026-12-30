# `gcloud anthos config operations`

Get and list operations for Anthos Config Controller instances. Back to [index](index.md).

### `describe`

Describe Anthos Config Controller operations.

```bash
gcloud anthos config operations describe OPERATION
gcloud anthos config operations describe my-operation --location=us-central1
```

- `--location`: The name of the Anthos Config Controller instance location. Currently, only…

### `list`

List Anthos Config Controller operations.

```bash
gcloud anthos config operations list
gcloud anthos config operations list --location=us-central1
gcloud anthos config operations list
```

- `--location`: ID of the operation-list or fully qualified identifier for the operation-list.…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`
