# `gcloud api-gateway operations`

Manage operations for Cloud API Gateways. Back to [index](index.md).

### `cancel`  ⚠️ write

Cancel a Cloud API Gateway operation.

```bash
gcloud api-gateway operations cancel OPERATION
gcloud api-gateway operations cancel NAME --location=us-central1
gcloud api-gateway operations cancel RESOURCE
```

- `--location`: Cloud location for operation. To set the `location` attribute: * provide the…

### `describe`

Show details about the Cloud API Gateway operation.

```bash
gcloud api-gateway operations describe OPERATION
gcloud api-gateway operations describe NAME --location=us-central1
gcloud api-gateway operations describe RESOURCE
```

- `--location`: Cloud location for operation. To set the `location` attribute: * provide the…

### `list`

List API Gateway operations.

```bash
gcloud api-gateway operations list
gcloud api-gateway operations list
gcloud api-gateway operations list --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`

### `wait`

Wait for a Cloud API Gateway operation to complete.

```bash
gcloud api-gateway operations wait OPERATION
gcloud api-gateway operations wait NAME --location=us-central1
gcloud api-gateway operations wait RESOURCE
```

- `--location`: Cloud location for operation. To set the `location` attribute: * provide the…
