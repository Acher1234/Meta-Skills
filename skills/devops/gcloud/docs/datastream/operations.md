# `gcloud datastream operations`

Manage Datastream operations. Back to [index](index.md).

### `cancel`  ⚠️ write

Cancel a Datastream operation.

```bash
gcloud datastream operations cancel OPERATION
gcloud datastream operations cancel OPERATION --location=us-central1
```

- `--location`: The location of the resources. To set the `location` attribute: * provide the…

Flags: `--endpoint-mode`

### `delete`  ⚠️ write

Delete a Datastream operation.

```bash
gcloud datastream operations delete OPERATION
gcloud datastream operations delete OPERATION --location=us-central1
```

- `--location`: The location of the resources. To set the `location` attribute: * provide the…

Flags: `--endpoint-mode`

### `describe`

Show details about a operation.

```bash
gcloud datastream operations describe OPERATION
gcloud datastream operations describe my-operation --location=us-central1
```

- `--location`: The location of the resources. To set the `location` attribute: * provide the…

Flags: `--endpoint-mode`

### `list`

List operations.

```bash
gcloud datastream operations list --location
gcloud datastream operations list --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--endpoint-mode`, `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
