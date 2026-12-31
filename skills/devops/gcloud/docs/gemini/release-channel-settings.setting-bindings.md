# `gcloud gemini release-channel-settings setting-bindings`

Manage Setting Binding resources. Back to [index](index.md).

### `create`  ⚠️ write

Create settingBindings.

```bash
gcloud gemini release-channel-settings setting-bindings create SETTING_BINDING --target
gcloud gemini release-channel-settings setting-bindings create
```

- `--target`: Target of the binding.
- `--location`: The location id of the settingBinding resource. To set the `location`…

Flags: `--async`, `--labels`, `--product`, `--release-channel-setting`, `--request-id`

### `delete`  ⚠️ write

Delete settingBindings.

```bash
gcloud gemini release-channel-settings setting-bindings delete SETTING_BINDING
gcloud gemini release-channel-settings setting-bindings delete
```

- `--location`: The location id of the settingBinding resource. To set the `location`…

Flags: `--async`, `--release-channel-setting`, `--request-id`

### `describe`

Describe settingBindings.

```bash
gcloud gemini release-channel-settings setting-bindings describe SETTING_BINDING
gcloud gemini release-channel-settings setting-bindings describe
```

- `--location`: The location id of the settingBinding resource. To set the `location`…

Flags: `--release-channel-setting`

### `list`

List settingBindings.

```bash
gcloud gemini release-channel-settings setting-bindings list --release-channel-setting
gcloud gemini release-channel-settings setting-bindings list
```

- `--release-channel-setting`: ID of the releaseChannelSetting or fully qualified identifier for the…
- `--location`: The location id of the releaseChannelSetting resource. To set the `location`…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update settingBindings.

```bash
gcloud gemini release-channel-settings setting-bindings update SETTING_BINDING
gcloud gemini release-channel-settings setting-bindings update
```

- `--location`: The location id of the settingBinding resource. To set the `location`…

Flags: `--async`, `--labels`, `--product`, `--release-channel-setting`, `--request-id`, `--target` (+3 more: `--help`)
