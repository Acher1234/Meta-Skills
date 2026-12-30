# `gcloud gemini operations`

Manage Operation resources. Back to [index](index.md).

### `cancel`  ⚠️ write

Cancel operations.

```bash
gcloud gemini operations cancel OPERATION
gcloud gemini operations cancel
```

- `--location`: The location id of the operation resource. To set the `location` attribute: *…

### `delete`  ⚠️ write

Delete operations.

```bash
gcloud gemini operations delete OPERATION
gcloud gemini operations delete
```

- `--location`: The location id of the operation resource. To set the `location` attribute: *…

### `describe`

Describe operations.

```bash
gcloud gemini operations describe OPERATION
gcloud gemini operations describe
```

- `--location`: The location id of the operation resource. To set the `location` attribute: *…

### `list`

List operations.

```bash
gcloud gemini operations list --location
gcloud gemini operations list
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `wait`

Wait operations.

```bash
gcloud gemini operations wait OPERATION
gcloud gemini operations wait
```

- `--location`: The location id of the operation resource. To set the `location` attribute: *…
