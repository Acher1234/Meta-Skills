# `gcloud logging operations`

Manage long running operations. Back to [index](index.md).

### `cancel`  ⚠️ write

Cancel a long running operation.

```bash
gcloud logging operations cancel OPERATION_ID --location
```

- `--location`: Location of the operation.

Flags: `--billing-account`, `--folder`, `--organization`, `--project`

### `describe`

Display the information about a long running operation.

```bash
gcloud logging operations describe OPERATION_ID --location
```

- `--location`: Location of the operation.

Flags: `--billing-account`, `--folder`, `--organization`, `--project`

### `list`

List long running operations.

```bash
gcloud logging operations list --location --operation-filter
gcloud logging operations list --location=LOCATION --operation-filter='request_type=CopyLogEntries'
gcloud logging operations list --location=LOCATION --operation-filter='request_type=CopyLogEntries AND operation_start_time>="2023-11-20T00:00:00Z"'
```

- `--location`: Location of the operations.
- `--operation-filter`: Filter expression that specifies the operations to return.

Flags: `--billing-account`, `--folder`, `--limit`, `--organization`, `--page-size`, `--page-token`, `--project`, `--sort-by`
