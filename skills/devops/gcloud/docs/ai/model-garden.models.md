# `gcloud ai model-garden models`

List and use Model Garden models. Back to [index](index.md).

### `deploy`  ⚠️ write

Deploy a model in Model Garden to a Vertex AI endpoint.

```bash
gcloud ai model-garden models deploy --model
```

- `--model`: The model to be deployed. If it is a Model Garden model, it should be in the…
- `--region`: ID of the region or fully qualified identifier for the region. To set the…

Flags: `--accelerator-count`, `--accelerator-type`, `--accept-eula`, `--asynchronous`, `--container-args`, `--container-command`, `--container-deployment-timeout-seconds`, `--container-env-vars`, `--container-grpc-ports`, `--container-health-probe-exec`, `--container-health-probe-period-seconds`, `--container-health-probe-timeout-seconds`, `--container-health-route`, `--container-image-uri`, `--container-ports`, `--container-predict-route`, `--container-shared-memory-size-mb`, `--container-startup-probe-exec`, `--container-startup-probe-period-seconds`, `--container-startup-probe-timeout-seconds` (+9 more: `--help`)

### `list`

List the publisher models in Model Garden.

```bash
gcloud ai model-garden models list
```

Flags: `--can-deploy-hugging-face-models`, `--filter`, `--full-resource-name`, `--limit`, `--model-filter`, `--page-size`, `--sort-by`

### `list-deployment-config`

List the machine specifications supported by and verified for a model in Model Garden.

```bash
gcloud ai model-garden models list-deployment-config --model
```

- `--model`: The model to be deployed. If it is a Model Garden model, it should be in the…

Flags: `--filter`, `--hugging-face-access-token`, `--sort-by`
