# `gcloud resource-manager capabilities`

Manage Cloud Folder Capabilities. Back to [index](index.md).

### `describe`

Show whether a Capability is enabled.

```bash
gcloud resource-manager capabilities describe CAPABILITY_ID
```

### `update`  ⚠️ write

Update a folder capability.

```bash
gcloud resource-manager capabilities update CAPABILITY_ID --enable
```

- `--enable`: Enable the Capability. Use `--enable` to enable and `--no-enable` to disable.

Flags:  (+1 more: `--help`)
