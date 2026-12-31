# `gcloud lustre operations`

Manage Operation resources. Back to [index](index.md).

### `cancel`  ⚠️ write

Cancel operations.

```bash
gcloud lustre operations cancel OPERATION
gcloud lustre operations cancel
```

- `--location`: The location id of the operation resource. To set the `location` attribute: *…

### `delete`  ⚠️ write

Delete operations.

```bash
gcloud lustre operations delete OPERATION
gcloud lustre operations delete
```

- `--location`: The location id of the operation resource. To set the `location` attribute: *…

### `describe`

Describe operations.

```bash
gcloud lustre operations describe OPERATION
gcloud lustre operations describe
```

- `--location`: The location id of the operation resource. To set the `location` attribute: *…

### `list`

List operations.

```bash
gcloud lustre operations list --location
gcloud lustre operations list
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `wait`

Wait operations.

```bash
gcloud lustre operations wait OPERATION
gcloud lustre operations wait
```

- `--location`: The location id of the operation resource. To set the `location` attribute: *…
