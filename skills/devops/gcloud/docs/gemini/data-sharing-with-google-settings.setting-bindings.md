# `gcloud gemini data-sharing-with-google-settings setting-bindings`

Manage Setting Binding resources. Back to [index](index.md).

### `create`  ⚠️ write

Create settingBindings.

```bash
gcloud gemini data-sharing-with-google-settings setting-bindings create SETTING_BINDING --target
gcloud gemini data-sharing-with-google-settings setting-bindings create
```

- `--target`: Target of the binding.
- `--location`: The location id of the settingBinding resource. To set the `location`…

Flags: `--async`, `--data-sharing-with-google-setting`, `--labels`, `--product`, `--request-id`

### `delete`  ⚠️ write

Delete settingBindings.

```bash
gcloud gemini data-sharing-with-google-settings setting-bindings delete SETTING_BINDING
gcloud gemini data-sharing-with-google-settings setting-bindings delete
```

- `--location`: The location id of the settingBinding resource. To set the `location`…

Flags: `--async`, `--data-sharing-with-google-setting`, `--request-id`

### `describe`

Describe settingBindings.

```bash
gcloud gemini data-sharing-with-google-settings setting-bindings describe SETTING_BINDING
gcloud gemini data-sharing-with-google-settings setting-bindings describe
```

- `--location`: The location id of the settingBinding resource. To set the `location`…

Flags: `--data-sharing-with-google-setting`

### `list`

List settingBindings.

```bash
gcloud gemini data-sharing-with-google-settings setting-bindings list --data-sharing-with-google-setting
gcloud gemini data-sharing-with-google-settings setting-bindings list
```

- `--data-sharing-with-google-setting`: ID of the dataSharingWithGoogleSetting or fully qualified identifier for the…
- `--location`: The location id of the dataSharingWithGoogleSetting resource. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update settingBindings.

```bash
gcloud gemini data-sharing-with-google-settings setting-bindings update SETTING_BINDING
gcloud gemini data-sharing-with-google-settings setting-bindings update
```

- `--location`: The location id of the settingBinding resource. To set the `location`…

Flags: `--async`, `--data-sharing-with-google-setting`, `--labels`, `--product`, `--request-id`, `--target` (+3 more: `--help`)
