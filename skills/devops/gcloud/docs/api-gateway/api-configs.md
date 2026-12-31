# `gcloud api-gateway api-configs`

Manage Cloud API Gateway API Configs. Back to [index](index.md).

### `create`  ⚠️ write

Add a new config to an API.

```bash
gcloud api-gateway api-configs create API_CONFIG (--grpc-files \| --openapi-spec)
gcloud api-gateway api-configs create my-config --api=my-api --openapi-spec=path/to/openapi_spec.yaml
```

- `--grpc-files`: Files describing the GRPC service. Google Service Configuration files in JSON…
- `--openapi-spec`: The OpenAPI specifications containing service configuration information, and…
- `--api`: API ID. To set the `api` attribute: * provide the argument `api_config` on the…

Flags: `--async`, `--backend-auth-service-account`, `--display-name`, `--labels`

### `delete`  ⚠️ write

Deletes a config from an API.

```bash
gcloud api-gateway api-configs delete API_CONFIG
gcloud api-gateway api-configs delete my-config --api=my-api
```

- `--api`: API ID. To set the `api` attribute: * provide the argument `api_config` on the…

Flags: `--async`

### `describe`

Show details about a specific API config.

```bash
gcloud api-gateway api-configs describe API_CONFIG
gcloud api-gateway api-configs describe my-config --api=my-api
```

- `--api`: API ID. To set the `api` attribute: * provide the argument `api_config` on the…

Flags: `--view`

### `list`

List configs for an API.

```bash
gcloud api-gateway api-configs list
gcloud api-gateway api-configs list
```

Flags: `--api`, `--filter`, `--limit`, `--page-size`, `--sort-by`

### `update`  ⚠️ write

Update an API Gateway API config.

```bash
gcloud api-gateway api-configs update API_CONFIG
gcloud api-gateway api-configs update my-config --api=my-api --display-name="New Display Name"
```

- `--api`: API ID. To set the `api` attribute: * provide the argument `api_config` on the…
- `--display-name`: Human readable name which can optionally be supplied.

Flags: `--async` (+3 more: `--help`)
