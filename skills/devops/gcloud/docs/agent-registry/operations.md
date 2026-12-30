# `gcloud agent-registry operations`

Manage Operation resources. Back to [index](index.md).

### `cancel`  ⚠️ write

Cancel operations.

```bash
gcloud agent-registry operations cancel OPERATION
gcloud agent-registry operations cancel
```

- `--location`: The location id of the operation resource. To set the `location` attribute: *…

### `delete`  ⚠️ write

Delete operations.

```bash
gcloud agent-registry operations delete OPERATION
gcloud agent-registry operations delete
```

- `--location`: The location id of the operation resource. To set the `location` attribute: *…

### `describe`

Describe operations.

```bash
gcloud agent-registry operations describe OPERATION
gcloud agent-registry operations describe
```

- `--location`: The location id of the operation resource. To set the `location` attribute: *…

### `list`

List operations.

```bash
gcloud agent-registry operations list --location
gcloud agent-registry operations list
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `wait`

Wait operations.

```bash
gcloud agent-registry operations wait OPERATION
gcloud agent-registry operations wait
```

- `--location`: The location id of the operation resource. To set the `location` attribute: *…
