# `gcloud resource-manager boundary-configs`

Manage Resource Manager boundary configurations. Back to [index](index.md).

### `describe`

Describe a boundary configuration.

```bash
gcloud resource-manager boundary-configs describe (--folder \| --organization)
```

- `--folder`: Folder ID.
- `--organization`: Organization ID.

### `update`  ⚠️ write

Update a boundary configuration.

```bash
gcloud resource-manager boundary-configs update (--clear-tag-key \| --tag-key) (--folder \| --organization)
```

- `--clear-tag-key`: Clear the tag key from the boundary config.
- `--folder`: Folder ID.
- `--organization`: Organization ID.
- `--tag-key`: The namespaced name of the tag key (e.g. 123456789012/env).

Flags: `--async`, `--etag`
