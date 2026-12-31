# `gcloud gemini gda-observability-settings`

Manage Gda Observability Setting resources. Back to [index](index.md).

### `create`  ⚠️ write

Create gdaObservabilitySettings.

```bash
gcloud gemini gda-observability-settings create GDA_OBSERVABILITY_SETTING
gcloud gemini gda-observability-settings create
```

- `--location`: The location id of the gdaObservabilitySetting resource. To set the `location`…

Flags: `--conversational-analytics-setting-feedback-enabled`, `--conversational-analytics-setting-logging-enabled`, `--conversational-analytics-setting-metrics-enabled`, `--conversational-analytics-setting-traces-enabled`, `--labels`, `--request-id`

### `delete`  ⚠️ write

Delete gdaObservabilitySettings.

```bash
gcloud gemini gda-observability-settings delete GDA_OBSERVABILITY_SETTING
gcloud gemini gda-observability-settings delete
```

- `--location`: The location id of the gdaObservabilitySetting resource. To set the `location`…

Flags: `--request-id`

### `describe`

Describe gdaObservabilitySettings.

```bash
gcloud gemini gda-observability-settings describe GDA_OBSERVABILITY_SETTING
gcloud gemini gda-observability-settings describe
```

- `--location`: The location id of the gdaObservabilitySetting resource. To set the `location`…

### `list`

List gdaObservabilitySettings.

```bash
gcloud gemini gda-observability-settings list --location
gcloud gemini gda-observability-settings list
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update gdaObservabilitySettings.

```bash
gcloud gemini gda-observability-settings update GDA_OBSERVABILITY_SETTING
gcloud gemini gda-observability-settings update
```

- `--location`: The location id of the gdaObservabilitySetting resource. To set the `location`…

Flags: `--conversational-analytics-setting-feedback-enabled`, `--conversational-analytics-setting-logging-enabled`, `--conversational-analytics-setting-metrics-enabled`, `--conversational-analytics-setting-traces-enabled`, `--labels`, `--request-id` (+4 more: `--help`)
