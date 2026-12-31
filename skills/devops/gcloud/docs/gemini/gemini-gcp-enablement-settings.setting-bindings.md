# `gcloud gemini gemini-gcp-enablement-settings setting-bindings`

Manage Setting Binding resources. Back to [index](index.md).

### `create`  ⚠️ write

Create settingBindings.

```bash
gcloud gemini gemini-gcp-enablement-settings setting-bindings create SETTING_BINDING --target
gcloud gemini gemini-gcp-enablement-settings setting-bindings create
```

- `--target`: Target of the binding.
- `--location`: The location id of the settingBinding resource. To set the `location`…

Flags: `--async`, `--gemini-gcp-enablement-setting`, `--labels`, `--product`, `--request-id`

### `delete`  ⚠️ write

Delete settingBindings.

```bash
gcloud gemini gemini-gcp-enablement-settings setting-bindings delete SETTING_BINDING
gcloud gemini gemini-gcp-enablement-settings setting-bindings delete
```

- `--location`: The location id of the settingBinding resource. To set the `location`…

Flags: `--async`, `--gemini-gcp-enablement-setting`, `--request-id`

### `describe`

Describe settingBindings.

```bash
gcloud gemini gemini-gcp-enablement-settings setting-bindings describe SETTING_BINDING
gcloud gemini gemini-gcp-enablement-settings setting-bindings describe
```

- `--location`: The location id of the settingBinding resource. To set the `location`…

Flags: `--gemini-gcp-enablement-setting`

### `list`

List settingBindings.

```bash
gcloud gemini gemini-gcp-enablement-settings setting-bindings list --gemini-gcp-enablement-setting
gcloud gemini gemini-gcp-enablement-settings setting-bindings list
```

- `--gemini-gcp-enablement-setting`: ID of the geminiGcpEnablementSetting or fully qualified identifier for the…
- `--location`: The location id of the geminiGcpEnablementSetting resource. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update settingBindings.

```bash
gcloud gemini gemini-gcp-enablement-settings setting-bindings update SETTING_BINDING
gcloud gemini gemini-gcp-enablement-settings setting-bindings update
```

- `--location`: The location id of the settingBinding resource. To set the `location`…

Flags: `--async`, `--gemini-gcp-enablement-setting`, `--labels`, `--product`, `--request-id`, `--target` (+3 more: `--help`)
