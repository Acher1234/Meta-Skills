# `gcloud dns operations`

Manage your Cloud DNS operations. Back to [index](index.md).

### `describe`

Describe an operation.

```bash
gcloud dns operations describe OPERATION_ID --zone
```

- `--zone`: Name of zone to get operations from.

### `list`

List Cloud DNS operations.

```bash
gcloud dns operations list --zones
```

- `--zones`: IDs of the zones or fully qualified identifiers for the zones. To set the…

Flags: `--filter`, `--limit`, `--sort-by`
