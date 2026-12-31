# `gcloud service-directory endpoints`

Manage Service Directory endpoints. Back to [index](index.md).

### `create`  ⚠️ write

Creates an endpoint.

```bash
gcloud service-directory endpoints create ENDPOINT
gcloud service-directory endpoints create my-endpoint --service=my-service --namespace=my-namespace --location=us-east1 --address=1.2.3.4 --port=5 --annotations=a=b,c=d  --network=projects/123456789/locations/global/networks/default
```

- `--location`: The name of the region for the endpoint. To set the `location` attribute: *…
- `--service`: The name of the service for the endpoint. To set the `service` attribute: *…
- `--namespace`: The name of the namespace for the endpoint. To set the `namespace` attribute:…
- `--address`: IPv4 or IPv6 address of the endpoint. The default is empty string.
- `--port`: Port that the endpoint is running on, must be in the range of [0, 65535]. The…

Flags: `--annotations`, `--network`

### `delete`  ⚠️ write

Deletes an endpoint.

```bash
gcloud service-directory endpoints delete ENDPOINT
gcloud service-directory endpoints delete my-endpoint --service=my-service --namespace=my-namespace --location=us-east1
```

- `--location`: The name of the region for the endpoint. To set the `location` attribute: *…
- `--service`: The name of the service for the endpoint. To set the `service` attribute: *…
- `--namespace`: The name of the namespace for the endpoint. To set the `namespace` attribute:…

### `describe`

Describes an endpoint.

```bash
gcloud service-directory endpoints describe ENDPOINT
gcloud service-directory endpoints describe my-endpoint --service=my-service --namespace=my-namespace --location=us-east1
```

- `--location`: The name of the region for the endpoint. To set the `location` attribute: *…
- `--service`: The name of the service for the endpoint. To set the `service` attribute: *…
- `--namespace`: The name of the namespace for the endpoint. To set the `namespace` attribute:…

### `list`

Lists endpoints.

```bash
gcloud service-directory endpoints list --service
gcloud service-directory endpoints list --service=my-service --namespace=my-namespace --location=us-east1
```

- `--service`: ID of the service or fully qualified identifier for the service. To set the…
- `--location`: The name of the region for the service. To set the `location` attribute: *…
- `--namespace`: The name of the namespace for the service. To set the `namespace` attribute: *…

Flags: `--filter`, `--page-size`, `--sort-by`

### `update`  ⚠️ write

Updates an endpoint.

```bash
gcloud service-directory endpoints update ENDPOINT
gcloud service-directory endpoints update my-endpoint --service=my-service --namespace=my-namespace --location=us-east1 --address=1.2.3.4 --port=5 --annotations=a=b,c=d
```

- `--location`: The name of the region for the endpoint. To set the `location` attribute: *…
- `--service`: The name of the service for the endpoint. To set the `service` attribute: *…
- `--namespace`: The name of the namespace for the endpoint. To set the `namespace` attribute:…
- `--address`: IPv4 or IPv6 address of the endpoint. The default is empty string.
- `--port`: Port that the endpoint is running on, must be in the range of [0, 65535]. The…

Flags: `--annotations`
