# `gcloud gemini logging-settings`

Manage Logging Setting resources. Back to [index](index.md).

### `create`  ⚠️ write

Create loggingSettings.

```bash
gcloud gemini logging-settings create LOGGING_SETTING
gcloud gemini logging-settings create
```

- `--location`: The location id of the loggingSetting resource. To set the `location`…

Flags: `--labels`, `--log-metadata`, `--log-prompts-and-responses`, `--request-id`

### `delete`  ⚠️ write

Delete loggingSettings.

```bash
gcloud gemini logging-settings delete LOGGING_SETTING
gcloud gemini logging-settings delete
```

- `--location`: The location id of the loggingSetting resource. To set the `location`…

Flags: `--request-id`

### `describe`

Describe loggingSettings.

```bash
gcloud gemini logging-settings describe LOGGING_SETTING
gcloud gemini logging-settings describe
```

- `--location`: The location id of the loggingSetting resource. To set the `location`…

### `list`

List loggingSettings.

```bash
gcloud gemini logging-settings list --location
gcloud gemini logging-settings list
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update loggingSettings.

```bash
gcloud gemini logging-settings update LOGGING_SETTING
gcloud gemini logging-settings update
```

- `--location`: The location id of the loggingSetting resource. To set the `location`…

Flags: `--labels`, `--log-metadata`, `--log-prompts-and-responses`, `--request-id` (+3 more: `--help`)
