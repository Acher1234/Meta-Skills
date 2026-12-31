# `gcloud active-directory operations`

Manage Managed Microsoft AD operations. Back to [index](index.md).

### `cancel`  ⚠️ write

Cancel a Managed Microsoft AD operation.

```bash
gcloud active-directory operations cancel NAME
gcloud active-directory operations cancel operation-1484002552235-425b144f8c3f8-81aa4b49-0830d1e9
```

### `describe`

Describe a Managed Microsoft AD operation.

```bash
gcloud active-directory operations describe OPERATION
gcloud active-directory operations describe operation-1484002552235-425b144f8c3f8-81aa4b49-0830d1e9
```

### `list`

List Managed Microsoft AD operations.

```bash
gcloud active-directory operations list
gcloud active-directory operations list --limit=5
```

- `--limit`: Maximum number of resources to list. The default is *unlimited*. This flag…

Flags: `--filter`, `--page-size`, `--sort-by`
