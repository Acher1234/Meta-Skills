# `gcloud gemini code-tools-settings`

Manage Code Tools Setting resources. Back to [index](index.md).

### `create`  ⚠️ write

Create codeToolsSettings.

```bash
gcloud gemini code-tools-settings create CODE_TOOLS_SETTING --enabled-tool
gcloud gemini code-tools-settings create
```

- `--enabled-tool`: Required, Represents the full set of enabled tools. *accountConnector*::: Link…
- `--location`: The location id of the codeToolsSetting resource. To set the `location`…

Flags: `--labels`, `--request-id`

### `delete`  ⚠️ write

Delete codeToolsSettings.

```bash
gcloud gemini code-tools-settings delete CODE_TOOLS_SETTING
gcloud gemini code-tools-settings delete
```

- `--location`: The location id of the codeToolsSetting resource. To set the `location`…

Flags: `--force`, `--request-id`

### `describe`

Describe codeToolsSettings.

```bash
gcloud gemini code-tools-settings describe CODE_TOOLS_SETTING
gcloud gemini code-tools-settings describe
```

- `--location`: The location id of the codeToolsSetting resource. To set the `location`…

### `list`

List codeToolsSettings.

```bash
gcloud gemini code-tools-settings list --location
gcloud gemini code-tools-settings list
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update codeToolsSettings.

```bash
gcloud gemini code-tools-settings update CODE_TOOLS_SETTING
gcloud gemini code-tools-settings update
```

- `--location`: The location id of the codeToolsSetting resource. To set the `location`…

Flags: `--enabled-tool`, `--labels`, `--request-id` (+6 more: `--help`)
