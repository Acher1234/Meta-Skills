# `gcloud oracle-database operations`

Manage Operation resources. Back to [index](index.md).

### `cancel`  ⚠️ write

Cancel operations.

```bash
gcloud oracle-database operations cancel OPERATION
gcloud oracle-database operations cancel
```

- `--location`: The location id of the operation resource. To set the `location` attribute: *…

### `delete`  ⚠️ write

Delete operations.

```bash
gcloud oracle-database operations delete OPERATION
gcloud oracle-database operations delete
```

- `--location`: The location id of the operation resource. To set the `location` attribute: *…

### `describe`

Describe operations.

```bash
gcloud oracle-database operations describe OPERATION
gcloud oracle-database operations describe
```

- `--location`: The location id of the operation resource. To set the `location` attribute: *…

### `list`

List operations.

```bash
gcloud oracle-database operations list --location
gcloud oracle-database operations list
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `wait`

Wait operations.

```bash
gcloud oracle-database operations wait OPERATION
gcloud oracle-database operations wait
```

- `--location`: The location id of the operation resource. To set the `location` attribute: *…
