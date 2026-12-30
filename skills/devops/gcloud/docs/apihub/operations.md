# `gcloud apihub operations`

Manage Operation resources. Back to [index](index.md).

### `cancel`  ⚠️ write

Cancel operations.

```bash
gcloud apihub operations cancel OPERATION
gcloud apihub operations cancel
```

- `--location`: The location id of the operation resource. To set the `location` attribute: *…

### `delete`  ⚠️ write

Delete operations.

```bash
gcloud apihub operations delete OPERATION
gcloud apihub operations delete
```

- `--location`: The location id of the operation resource. To set the `location` attribute: *…

### `describe`

Describe operations.

```bash
gcloud apihub operations describe OPERATION
gcloud apihub operations describe
```

- `--location`: The location id of the operation resource. To set the `location` attribute: *…

### `list`

List operations.

```bash
gcloud apihub operations list --location
gcloud apihub operations list
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `wait`

Wait operations.

```bash
gcloud apihub operations wait OPERATION
gcloud apihub operations wait
```

- `--location`: The location id of the operation resource. To set the `location` attribute: *…
