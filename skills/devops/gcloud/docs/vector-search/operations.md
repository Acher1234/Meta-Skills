# `gcloud vector-search operations`

Manage Operation resources. Back to [index](index.md).

### `cancel`  ⚠️ write

Cancel an operation.

```bash
gcloud vector-search operations cancel OPERATION
gcloud vector-search operations cancel operation-1234567890 --location=us-central1 --project=my-project
```

- `--location`: The location id of the operation resource. To set the `location` attribute: *…

### `delete`  ⚠️ write

Delete an operation.

```bash
gcloud vector-search operations delete OPERATION
gcloud vector-search operations delete operation-1234567890 --location=us-central1 --project=my-project
```

- `--location`: The location id of the operation resource. To set the `location` attribute: *…

### `describe`

Describe an operation.

```bash
gcloud vector-search operations describe OPERATION
gcloud vector-search operations describe operation-1234567890 --location=us-central1 --project=my-project
```

- `--location`: The location id of the operation resource. To set the `location` attribute: *…

### `list`

List operations.

```bash
gcloud vector-search operations list --location
gcloud vector-search operations list --location=us-central1 --project=my-project
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `wait`

Wait for an operation to complete.

```bash
gcloud vector-search operations wait OPERATION
gcloud vector-search operations wait operation-1234567890 --location=us-central1 --project=my-project
```

- `--location`: The location id of the operation resource. To set the `location` attribute: *…
