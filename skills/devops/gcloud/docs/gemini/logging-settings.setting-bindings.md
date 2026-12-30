# `gcloud gemini logging-settings setting-bindings`

Manage Setting Binding resources. Back to [index](index.md).

### `create`  ⚠️ write

Create settingBindings.

```bash
gcloud gemini logging-settings setting-bindings create SETTING_BINDING --target
gcloud gemini logging-settings setting-bindings create
```

- `--target`: Target of the binding.
- `--location`: The location id of the settingBinding resource. To set the `location`…

Flags: `--async`, `--labels`, `--logging-setting`, `--product`, `--request-id`

### `delete`  ⚠️ write

Delete settingBindings.

```bash
gcloud gemini logging-settings setting-bindings delete SETTING_BINDING
gcloud gemini logging-settings setting-bindings delete
```

- `--location`: The location id of the settingBinding resource. To set the `location`…

Flags: `--async`, `--logging-setting`, `--request-id`

### `describe`

Describe settingBindings.

```bash
gcloud gemini logging-settings setting-bindings describe SETTING_BINDING
gcloud gemini logging-settings setting-bindings describe
```

- `--location`: The location id of the settingBinding resource. To set the `location`…

Flags: `--logging-setting`

### `list`

List settingBindings.

```bash
gcloud gemini logging-settings setting-bindings list --logging-setting
gcloud gemini logging-settings setting-bindings list
```

- `--logging-setting`: ID of the loggingSetting or fully qualified identifier for the loggingSetting.…
- `--location`: The location id of the loggingSetting resource. To set the `location`…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update settingBindings.

```bash
gcloud gemini logging-settings setting-bindings update SETTING_BINDING
gcloud gemini logging-settings setting-bindings update
```

- `--location`: The location id of the settingBinding resource. To set the `location`…

Flags: `--async`, `--labels`, `--logging-setting`, `--product`, `--request-id`, `--target` (+3 more: `--help`)
