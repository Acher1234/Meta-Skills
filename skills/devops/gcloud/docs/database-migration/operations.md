# `gcloud database-migration operations`

Manage Database Migration Service operations. Back to [index](index.md).

### `delete`  ⚠️ write

Delete a Database Migration Service operation.

```bash
gcloud database-migration operations delete OPERATION
gcloud database-migration operations delete OPERATION --region=us-central1
```

- `--region`: The name of the region. To set the `region` attribute: * provide the argument…

Flags: `--endpoint-mode`

### `describe`

Show details about a operation.

```bash
gcloud database-migration operations describe OPERATION
gcloud database-migration operations describe my-operation --region=us-central1
```

- `--region`: The name of the region. To set the `region` attribute: * provide the argument…

Flags: `--endpoint-mode`

### `list`

List operations.

```bash
gcloud database-migration operations list --region
gcloud database-migration operations list --region=us-central1
```

- `--region`: ID of the region or fully qualified identifier for the region. To set the…

Flags: `--endpoint-mode`, `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
