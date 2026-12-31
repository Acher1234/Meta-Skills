# `gcloud resource-manager capability-configs`

Manage Cloud Resource Manager CapabilityConfigs. Back to [index](index.md).

### `create`  ⚠️ write

Create a CapabilityConfig under a parent Organization, Folder, or Project.

```bash
gcloud resource-manager capability-configs create CAPABILITY_CONFIG --types
```

- `--types`: Comma-separated list of CapabilityConfig types (e.g. app-management,…

Flags: `--async`, `--boundaries`, `--display-name`, `--folder`, `--management-project`, `--organization`, `--project`

### `delete`  ⚠️ write

Delete a CapabilityConfig.

```bash
gcloud resource-manager capability-configs delete CAPABILITY_CONFIG
```

Flags: `--async`, `--folder`, `--organization`, `--project`

### `describe`

Describe a CapabilityConfig.

```bash
gcloud resource-manager capability-configs describe CAPABILITY_CONFIG
```

Flags: `--folder`, `--organization`, `--project`

### `list`

List CapabilityConfigs that are direct children of a parent resource.

```bash
gcloud resource-manager capability-configs list (--folder \| --organization \| --project)
```

- `--folder`: Folder ID or full resource name.
- `--organization`: Organization ID or full resource name.
- `--project`: Project number or full resource name.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a CapabilityConfig.

```bash
gcloud resource-manager capability-configs update CAPABILITY_CONFIG
```

Flags: `--async`, `--boundaries`, `--display-name`, `--etag`, `--folder`, `--organization`, `--project`, `--types` (+1 more: `--help`)
