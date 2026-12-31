# `gcloud ai endpoints`

Manage Vertex AI endpoints. Back to [index](index.md).

### `create`  ⚠️ write

Create a new Vertex AI endpoint.

```bash
gcloud ai endpoints create --display-name
```

- `--display-name`: Display name of the endpoint.
- `--region`: ID of the region or fully qualified identifier for the region. To set the…

Flags: `--description`, `--encryption-kms-key-name`, `--endpoint-id`, `--labels`, `--network`, `--request-response-logging-rate`, `--request-response-logging-table`

### `delete`  ⚠️ write

Delete an existing Vertex AI endpoint.

```bash
gcloud ai endpoints delete ENDPOINT
```

- `--region`: Cloud region for the endpoint. To set the `region` attribute: * provide the…

### `deploy-model`  ⚠️ write

Deploy a model to an existing Vertex AI endpoint.

```bash
gcloud ai endpoints deploy-model ENDPOINT --display-name --model
```

- `--display-name`: Display name of the deployed model.
- `--model`: ID of the uploaded model.
- `--region`: Cloud region for the endpoint. To set the `region` attribute: * provide the…

Flags: `--accelerator`, `--autoscaling-metric-specs`, `--deployed-model-id`, `--disable-container-logging`, `--enable-access-logging`, `--gpu-partition-size`, `--machine-type`, `--max-replica-count`, `--min-replica-count`, `--required-replica-count`, `--reservation-affinity`, `--service-account`, `--spot`, `--traffic-split`

### `describe`

Describe an existing Vertex AI endpoint.

```bash
gcloud ai endpoints describe ENDPOINT
```

- `--region`: Cloud region for the endpoint. To set the `region` attribute: * provide the…

### `direct-predict`  ⚠️ write

Run Vertex AI online direct prediction.

```bash
gcloud ai endpoints direct-predict ENDPOINT --json-request
```

- `--json-request`: Path to a local file containing the body of a JSON request. An example of a…
- `--region`: Cloud region for the endpoint. To set the `region` attribute: * provide the…

### `direct-raw-predict`  ⚠️ write

Run Vertex AI online direct raw prediction.

```bash
gcloud ai endpoints direct-raw-predict ENDPOINT --json-request
```

- `--json-request`: Path to a local file containing the body of a JSON request. An example of a…
- `--region`: Cloud region for the endpoint. To set the `region` attribute: * provide the…

### `explain`

Request an online explanation from an Vertex AI endpoint.

```bash
gcloud ai endpoints explain ENDPOINT --json-request
```

- `--json-request`: Path to a local file containing the body of a JSON request. An example of a…
- `--region`: Cloud region for the endpoint. To set the `region` attribute: * provide the…

Flags: `--deployed-model-id`

### `list`

List existing Vertex AI endpoints.

```bash
gcloud ai endpoints list
```

- `--region`: ID of the region or fully qualified identifier for the region. To set the…

Flags: `--filter`, `--limit`, `--list-model-garden-endpoints-only`, `--page-size`, `--sort-by`, `--uri`

### `predict`  ⚠️ write

Run Vertex AI online prediction.

```bash
gcloud ai endpoints predict ENDPOINT --json-request
```

- `--json-request`: Path to a local file containing the body of a JSON request. An example of a…
- `--region`: Cloud region for the endpoint. To set the `region` attribute: * provide the…

### `raw-predict`  ⚠️ write

Run Vertex AI online raw prediction.

```bash
gcloud ai endpoints raw-predict ENDPOINT --request
```

- `--request`: The request to send to the endpoint. If the request starts with the letter…
- `--region`: Cloud region for the endpoint. To set the `region` attribute: * provide the…

Flags: `--http-headers`

### `stream-direct-predict`  ⚠️ write

Run Vertex AI online stream direct prediction.

```bash
gcloud ai endpoints stream-direct-predict ENDPOINT --json-request
```

- `--json-request`: Path to a local file containing the body of a JSON request. An example of a…
- `--region`: Cloud region for the endpoint. To set the `region` attribute: * provide the…

### `stream-direct-raw-predict`  ⚠️ write

Run Vertex AI online stream direct raw prediction.

```bash
gcloud ai endpoints stream-direct-raw-predict ENDPOINT --json-request
```

- `--json-request`: Path to a local file containing the body of a JSON request. An example of a…
- `--region`: Cloud region for the endpoint. To set the `region` attribute: * provide the…

### `stream-raw-predict`  ⚠️ write

Run Vertex AI online stream raw prediction.

```bash
gcloud ai endpoints stream-raw-predict ENDPOINT --request
```

- `--request`: The request to send to the endpoint. If the request starts with the letter…
- `--region`: Cloud region for the endpoint. To set the `region` attribute: * provide the…

Flags: `--http-headers`

### `undeploy-model`  ⚠️ write

Undeploy a model from an existing Vertex AI endpoint.

```bash
gcloud ai endpoints undeploy-model ENDPOINT --deployed-model-id
```

- `--deployed-model-id`: Id of the deployed model.
- `--region`: Cloud region for the endpoint. To set the `region` attribute: * provide the…

Flags: `--traffic-split`

### `update`  ⚠️ write

Update an existing Vertex AI endpoint.

```bash
gcloud ai endpoints update ENDPOINT
```

- `--region`: Cloud region for the endpoint. To set the `region` attribute: * provide the…

Flags: `--description`, `--disable-request-response-logging`, `--display-name`, `--request-response-logging-rate`, `--request-response-logging-table`, `--traffic-split` (+4 more: `--help`)
