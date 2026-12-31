# `gcloud recommender recommender-config`

Manage Cloud resource recommender configuration. Back to [index](index.md).

### `describe`

Describe a recommender configuration.

```bash
gcloud recommender recommender-config describe RECOMMENDER (--billing-account \| --organization \| --project) --location
gcloud recommender recommender-config describe ${RECOMMENDER} --project=${PROJECT} --location=${LOCATION}
```

- `--location`: Location to use for this invocation.
- `--billing-account`: The Google Cloud billing account ID to use for this invocation.
- `--organization`: The Google Cloud organization ID to use for this invocation.
- `--project`: The Google Cloud project ID. Overrides the default *core/project* property…

### `update`  ⚠️ write

Update a recommender configuration.

```bash
gcloud recommender recommender-config update RECOMMENDER (--billing-account \| --organization \| --project) --etag --location
gcloud recommender recommender-config update ${RECOMMENDER} --project=${PROJECT} --location=${LOCATION}
```

- `--location`: Location to use for this invocation.
- `--billing-account`: The Google Cloud billing account ID to use for this invocation.
- `--etag`: Etag of the recommender configuration.
- `--organization`: The Google Cloud organization ID to use for this invocation.
- `--project`: The Google Cloud project ID. Overrides the default *core/project* property…

Flags: `--annotations`, `--config-file`, `--display-name`, `--validate-only`
