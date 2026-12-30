# `gcloud sql operations`

Provide commands for working with Cloud SQL instance operations. Back to [index](index.md).

### `cancel`  ⚠️ write

Cancels a Cloud SQL instance operation.

```bash
gcloud sql operations cancel OPERATION
gcloud sql operations cancel prod-operation-id
```

### `describe`

Retrieves information about a Cloud SQL instance operation.

```bash
gcloud sql operations describe OPERATION
gcloud sql operations describe prod-operation-id
```

### `list`

Lists all instance operations for the given Cloud SQL instance.

```bash
gcloud sql operations list --instance
gcloud sql operations list --instance=prod-instance
gcloud sql operations list --instance=prod-instance --limit=10
```

- `--instance`: Cloud SQL instance ID.
- `--limit`: Maximum number of resources to list. The default is *unlimited*. This flag…

Flags: `--filter`, `--page-size`, `--sort-by`, `--uri`

### `wait`

Waits for one or more operations to complete.

```bash
gcloud sql operations wait OPERATION …
```

Flags: `--timeout`
