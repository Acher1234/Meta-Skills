# `gcloud recommender insight-type-config`

Manage Cloud resource insight type configuration. Back to [index](index.md).

### `describe`

Describe an insight type configuration.

```bash
gcloud recommender insight-type-config describe INSIGHT_TYPE (--billing-account \| --organization \| --project) --location
gcloud recommender insight-type-config describe ${INSIGHT_TYPE} --project=${PROJECT} --location=${LOCATION}
```

- `--location`: Location to use for this invocation.
- `--billing-account`: The Google Cloud billing account ID to use for this invocation.
- `--organization`: The Google Cloud organization ID to use for this invocation.
- `--project`: The Google Cloud project ID. Overrides the default *core/project* property…

### `update`  ⚠️ write

Update an insight type configuration.

```bash
gcloud recommender insight-type-config update INSIGHT_TYPE (--billing-account \| --organization \| --project) --etag --location
gcloud recommender insight-type-config update ${INSIGHT_TYPE} --project=${PROJECT} --location=${LOCATION}
```

- `--location`: Location to use for this invocation.
- `--billing-account`: The Google Cloud billing account ID to use for this invocation.
- `--etag`: Etag of the insight type configuration.
- `--organization`: The Google Cloud organization ID to use for this invocation.
- `--project`: The Google Cloud project ID. Overrides the default *core/project* property…

Flags: `--annotations`, `--config-file`, `--display-name`, `--validate-only`
