# `gcloud design-center operations`

Manage Operation resources. Back to [index](index.md).

### `cancel`  ⚠️ write

Cancel operations.

```bash
gcloud design-center operations cancel OPERATION
gcloud design-center operations cancel
```

- `--location`: The location id of the operation resource. To set the `location` attribute: *…

### `delete`  ⚠️ write

Delete operations.

```bash
gcloud design-center operations delete OPERATION
gcloud design-center operations delete
```

- `--location`: The location id of the operation resource. To set the `location` attribute: *…

### `describe`

Describe operations.

```bash
gcloud design-center operations describe OPERATION
gcloud design-center operations describe
```

- `--location`: The location id of the operation resource. To set the `location` attribute: *…

### `list`

List operations.

```bash
gcloud design-center operations list --location
gcloud design-center operations list
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `wait`

Wait for an operation to complete.

```bash
gcloud design-center operations wait OPERATION
gcloud design-center operations wait myOperation --project=my-project --location=us-central1
```

- `--location`: The location id of the operation resource. To set the `location` attribute: *…
