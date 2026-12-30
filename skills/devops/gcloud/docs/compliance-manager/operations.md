# `gcloud compliance-manager operations`

Manage Operation resources. Back to [index](index.md).

### `cancel`  ⚠️ write

Cancel operations.

```bash
gcloud compliance-manager operations cancel OPERATION
gcloud compliance-manager operations cancel
```

- `--location`: The location id of the operation resource. To set the `location` attribute: *…

Flags: `--organization`

### `delete`  ⚠️ write

Delete operations.

```bash
gcloud compliance-manager operations delete OPERATION
gcloud compliance-manager operations delete
```

- `--location`: The location id of the operation resource. To set the `location` attribute: *…

Flags: `--organization`

### `describe`

Describe operations.

```bash
gcloud compliance-manager operations describe OPERATION
gcloud compliance-manager operations describe
```

- `--location`: The location id of the operation resource. To set the `location` attribute: *…

Flags: `--organization`

### `list`

List operations.

```bash
gcloud compliance-manager operations list --location
gcloud compliance-manager operations list
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--organization`, `--page-size`, `--sort-by`, `--uri`

### `wait`

Wait operations.

```bash
gcloud compliance-manager operations wait OPERATION
gcloud compliance-manager operations wait
```

- `--location`: The location id of the operation resource. To set the `location` attribute: *…

Flags: `--organization`
