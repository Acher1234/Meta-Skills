# `gcloud ai models`

Manage Vertex AI models. Back to [index](index.md).

### `copy`  ⚠️ write

Copy a model.

```bash
gcloud ai models copy --source-model
```

- `--source-model`: The resource name of the Model to copy. That Model must be in the same…
- `--region`: ID of the region or fully qualified identifier for the region. To set the…

Flags: `--destination-model-id`, `--destination-parent-model`, `--kms-key-name`

### `delete`  ⚠️ write

Delete an existing Vertex AI model.

```bash
gcloud ai models delete MODEL
```

- `--region`: Cloud region for the model. To set the `region` attribute: * provide the…

### `delete-version`  ⚠️ write

Delete an existing Vertex AI model version.

```bash
gcloud ai models delete-version MODEL_VERSION
```

- `--region`: Cloud region for the model. To set the `region` attribute: * provide the…

### `describe`

Get detailed model information about the given model id.

```bash
gcloud ai models describe MODEL
```

- `--region`: Cloud region for the model. To set the `region` attribute: * provide the…

### `list`

List the models of the given project and region.

```bash
gcloud ai models list
```

- `--region`: ID of the region or fully qualified identifier for the region. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `list-version`

List the model versions of the given region and model.

```bash
gcloud ai models list-version MODEL
```

- `--region`: Cloud region for the model. To set the `region` attribute: * provide the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `upload`  ⚠️ write

Upload a new model.

```bash
gcloud ai models upload --container-image-uri --display-name
```

- `--container-image-uri`: URI of the Model serving container file in the Container Registry (e.g.…
- `--display-name`: Display name of the model.
- `--region`: ID of the region or fully qualified identifier for the region. To set the…

Flags: `--artifact-uri`, `--container-args`, `--container-command`, `--container-deployment-timeout-seconds`, `--container-env-vars`, `--container-grpc-ports`, `--container-health-probe-exec`, `--container-health-probe-period-seconds`, `--container-health-probe-timeout-seconds`, `--container-health-route`, `--container-ports`, `--container-predict-route`, `--container-shared-memory-size-mb`, `--container-startup-probe-exec`, `--container-startup-probe-period-seconds`, `--container-startup-probe-timeout-seconds`, `--description`, `--explanation-metadata-file`, `--explanation-method`, `--explanation-path-count` (+9 more: `--help`)
