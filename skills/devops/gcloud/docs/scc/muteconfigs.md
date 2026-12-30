# `gcloud scc muteconfigs`

Manage Cloud SCC (Security Command Center) mute configs. Back to [index](index.md).

### `create`  ⚠️ write

Create a Security Command Center mute config.

```bash
gcloud scc muteconfigs create MUTE_CONFIG
gcloud scc muteconfigs create test-mute-config --organization=123 --description="This is a test mute config" --filter="category=\"XSS_SCRIPTING\""
gcloud scc muteconfigs create test-mute-config --folder=456 --description="This is a test mute config" --filter="category=\"XSS_SCRIPTING\""
```

- `--location`: When data residency controls are enabled, this attribute specifies the…
- `--organization`: Organization where the mute config resides. Formatted as `organizations/123`…
- `--description`: The text that will be used to describe a mute configuration.
- `--filter`: The filter string which will applied to findings muted by a mute configuration.
- `--folder`: Folder where the mute config resides. Formatted as `folders/456` or just `456`.

Flags: `--expiry-time`, `--project`, `--type`

### `delete`  ⚠️ write

Delete a Security Command Center mute config.

```bash
gcloud scc muteconfigs delete MUTE_CONFIG
gcloud scc muteconfigs delete test-mute-config --organization=123
gcloud scc muteconfigs delete test-mute-config --folder=456
```

- `--location`: When data residency controls are enabled, this attribute specifies the…
- `--organization`: Organization where the mute config resides. Formatted as `organizations/123`…
- `--folder`: Folder where the mute config resides. Formatted as `folders/456` or just `456`.

Flags: `--project`

### `get`

Get a Security Command Center mute config.

```bash
gcloud scc muteconfigs get MUTE_CONFIG
gcloud scc muteconfigs get test-mute-config --organization=123
gcloud scc muteconfigs get test-mute-config --folder=456
```

- `--location`: When data residency controls are enabled, this attribute specifies the…
- `--organization`: Organization where the mute config resides. Formatted as `organizations/123`…
- `--folder`: Folder where the mute config resides. Formatted as `folders/456` or just `456`.

Flags: `--project`

### `list`

ListSecurity Command Center mute configs.

```bash
gcloud scc muteconfigs list (--folder \| --organization \| --project)
gcloud scc muteconfigs list --organization=123
gcloud scc muteconfigs list --folder=456
```

- `--project`: Project (id or number) where the mute config resides. Formatted as…
- `--organization`: Organization where the mute config resides. Formatted as `organizations/123`…
- `--folder`: Folder where the mute config resides. Formatted as `folders/456` or just `456`.
- `--location`: When data residency controls are enabled, this attribute specifies the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `update`  ⚠️ write

Update a Security Command Center mute config.

```bash
gcloud scc muteconfigs update MUTE_CONFIG
gcloud scc muteconfigs update test-mute-config --organization=123 --description="This is a test mute config" --filter="category=\"XSS_SCRIPTING\""
gcloud scc muteconfigs update test-mute-config --folder=456 --description="This is a test mute config" --filter="category=\"XSS_SCRIPTING\""
```

- `--location`: When data residency controls are enabled, this attribute specifies the…
- `--organization`: Organization where the mute config resides. Formatted as `organizations/123`…
- `--description`: The text that will be used to describe a mute configuration.
- `--filter`: The filter string which will applied to findings muted by a mute configuration.
- `--folder`: Folder where the mute config resides. Formatted as `folders/456` or just `456`.

Flags: `--expiry-time`, `--project` (+1 more: `--help`)
