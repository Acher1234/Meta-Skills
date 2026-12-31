# `gcloud network-services operations`

Manage Network Services Operations. Back to [index](index.md).

### `cancel`  ⚠️ write

Cancel a Network Services long running operation.

```bash
gcloud network-services operations cancel OPERATION
gcloud network-services operations cancel OPERATION_NAME
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

### `describe`

Show details of a Network Services long running operation.

```bash
gcloud network-services operations describe OPERATION
gcloud network-services operations describe OPERATION_NAME
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

### `list`

List all Network Services long running operations.

```bash
gcloud network-services operations list --location
gcloud network-services operations list --location=global
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `wait`

Poll a Network Services long running operation.

```bash
gcloud network-services operations wait OPERATION
gcloud network-services operations wait OPERATION_NAME
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
