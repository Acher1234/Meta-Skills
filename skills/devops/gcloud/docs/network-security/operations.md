# `gcloud network-security operations`

Manage Network Security Operations. Back to [index](index.md).

### `cancel`  ⚠️ write

Cancel a Network Security long running operation.

```bash
gcloud network-security operations cancel OPERATION
gcloud network-security operations cancel OPERATION_NAME
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

### `describe`

Show details of a Network Security long running operation.

```bash
gcloud network-security operations describe OPERATION
gcloud network-security operations describe OPERATION_NAME
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

### `list`

List all Network Security long running operations.

```bash
gcloud network-security operations list --location
gcloud network-security operations list --location=global
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `wait`

Poll a Network Security long running operation.

```bash
gcloud network-security operations wait OPERATION
gcloud network-security operations wait OPERATION_NAME
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
