# `gcloud gemini gda-observability-settings setting-bindings`

Manage Setting Binding resources. Back to [index](index.md).

### `create`  ⚠️ write

Create settingBindings.

```bash
gcloud gemini gda-observability-settings setting-bindings create SETTING_BINDING --target
gcloud gemini gda-observability-settings setting-bindings create
```

- `--target`: Target of the binding.
- `--location`: The location id of the settingBinding resource. To set the `location`…

Flags: `--async`, `--gda-observability-setting`, `--labels`, `--product`, `--request-id`

### `delete`  ⚠️ write

Delete settingBindings.

```bash
gcloud gemini gda-observability-settings setting-bindings delete SETTING_BINDING
gcloud gemini gda-observability-settings setting-bindings delete
```

- `--location`: The location id of the settingBinding resource. To set the `location`…

Flags: `--async`, `--gda-observability-setting`, `--request-id`

### `describe`

Describe settingBindings.

```bash
gcloud gemini gda-observability-settings setting-bindings describe SETTING_BINDING
gcloud gemini gda-observability-settings setting-bindings describe
```

- `--location`: The location id of the settingBinding resource. To set the `location`…

Flags: `--gda-observability-setting`

### `list`

List settingBindings.

```bash
gcloud gemini gda-observability-settings setting-bindings list --gda-observability-setting
gcloud gemini gda-observability-settings setting-bindings list
```

- `--gda-observability-setting`: ID of the gdaObservabilitySetting or fully qualified identifier for the…
- `--location`: The location id of the gdaObservabilitySetting resource. To set the `location`…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update settingBindings.

```bash
gcloud gemini gda-observability-settings setting-bindings update SETTING_BINDING
gcloud gemini gda-observability-settings setting-bindings update
```

- `--location`: The location id of the settingBinding resource. To set the `location`…

Flags: `--async`, `--gda-observability-setting`, `--labels`, `--product`, `--request-id`, `--target` (+3 more: `--help`)
