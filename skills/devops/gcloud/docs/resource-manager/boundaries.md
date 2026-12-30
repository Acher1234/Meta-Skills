# `gcloud resource-manager boundaries`

Manage Resource Manager boundaries. Back to [index](index.md).

### `create`  ⚠️ write

Create a new boundary.

```bash
gcloud resource-manager boundaries create BOUNDARY
```

Flags: `--async`, `--display-name`, `--folder`, `--organization`, `--tag-key`, `--tag-value`

### `delete`  ⚠️ write

Delete a boundary.

```bash
gcloud resource-manager boundaries delete BOUNDARY
```

Flags: `--async`, `--folder`, `--organization`

### `describe`

Describe a boundary.

```bash
gcloud resource-manager boundaries describe BOUNDARY
```

Flags: `--folder`, `--organization`

### `list`

List boundaries.

```bash
gcloud resource-manager boundaries list (--folder \| --organization)
```

- `--folder`: Folder ID.
- `--organization`: Organization ID.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a boundary.

```bash
gcloud resource-manager boundaries update BOUNDARY
```

Flags: `--async`, `--display-name`, `--etag`, `--folder`, `--organization`, `--tag-value`
