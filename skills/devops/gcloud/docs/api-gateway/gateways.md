# `gcloud api-gateway gateways`

Manage Cloud API Gateway Gateways. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add IAM policy binding to a gateway.

```bash
gcloud api-gateway gateways add-iam-policy-binding GATEWAY --member --role
gcloud api-gateway gateways add-iam-policy-binding my-gateway --member='user:test-user@gmail.com' --role='roles/editor
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--location`: Cloud location for gateway. To set the `location` attribute: * provide the…

### `create`  ⚠️ write

Create a new gateway.

```bash
gcloud api-gateway gateways create GATEWAY --api-config
gcloud api-gateway gateways create my-gateway --api=my-api --api-config=my-config --location=us-central1
```

- `--api-config`: ID of the api-config or fully qualified identifier for the api-config. To set…
- `--location`: Cloud location for gateway. To set the `location` attribute: * provide the…
- `--api`: API ID. To set the `api` attribute: * provide the argument `--api-config` on…

Flags: `--async`, `--display-name`, `--enable-streaming`, `--labels`

### `delete`  ⚠️ write

Delete an API Gateway.

```bash
gcloud api-gateway gateways delete GATEWAY
gcloud api-gateway gateways delete my-gateway --location=us-central1
```

- `--location`: Cloud location for gateway. To set the `location` attribute: * provide the…

Flags: `--async`

### `describe`

Show details about a specific gateway.

```bash
gcloud api-gateway gateways describe GATEWAY
gcloud api-gateway gateways describe my-gateway --location=us-central1
```

- `--location`: Cloud location for gateway. To set the `location` attribute: * provide the…

### `get-iam-policy`

Get the IAM policy for a gateway.

```bash
gcloud api-gateway gateways get-iam-policy GATEWAY
gcloud api-gateway gateways get-iam-policy my-gateway --location=us-central1
```

- `--location`: Cloud location for gateway. To set the `location` attribute: * provide the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List API Gateways.

```bash
gcloud api-gateway gateways list
gcloud api-gateway gateways list
gcloud api-gateway gateways list --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `remove-iam-policy-binding`  ⚠️ write

Remove IAM policy binding from a gateway.

```bash
gcloud api-gateway gateways remove-iam-policy-binding GATEWAY --member --role
gcloud api-gateway gateways remove-iam-policy-binding my-gateway --location='us-central1' --member='user:test-user@gmail.com' --role='roles/editor'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--location`: Cloud location for gateway. To set the `location` attribute: * provide the…

### `update`  ⚠️ write

Update an API Gateway.

```bash
gcloud api-gateway gateways update GATEWAY
gcloud api-gateway gateways update my-gateway --location=us-central1 --display-name="New Display Name"
```

- `--location`: Cloud location for gateway. To set the `location` attribute: * provide the…
- `--display-name`: Human readable name which can optionally be supplied.

Flags: `--api`, `--api-config`, `--async` (+3 more: `--help`)
