# `gcloud api-gateway apis`

Manage Cloud API Gateway APIs. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add IAM policy binding to a gateway.

```bash
gcloud api-gateway apis add-iam-policy-binding API --member --role
gcloud api-gateway apis add-iam-policy-binding my-api --member='user:test-user@gmail.com' --role='roles/editor
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…

### `create`  ⚠️ write

Create a new API.

```bash
gcloud api-gateway apis create API
gcloud api-gateway apis create my-api
```

Flags: `--async`, `--display-name`, `--labels`, `--managed-service`

### `delete`  ⚠️ write

Deletes an API.

```bash
gcloud api-gateway apis delete API
gcloud api-gateway apis delete my-api
```

Flags: `--async`

### `describe`

Show details about a specific API.

```bash
gcloud api-gateway apis describe API
gcloud api-gateway apis describe my-api
```

### `get-iam-policy`

Get the IAM policy for an API.

```bash
gcloud api-gateway apis get-iam-policy API
gcloud api-gateway apis get-iam-policy my-api
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List APIs.

```bash
gcloud api-gateway apis list
gcloud api-gateway apis list
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `remove-iam-policy-binding`  ⚠️ write

Remove IAM policy binding to a gateway.

```bash
gcloud api-gateway apis remove-iam-policy-binding API --member --role
gcloud api-gateway apis remove-iam-policy-binding my-api --member='user:test-user@gmail.com' --role='roles/editor'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.

### `update`  ⚠️ write

Update an API Gateway API.

```bash
gcloud api-gateway apis update API
gcloud api-gateway apis update my-api --display-name="New Display Name"
```

- `--display-name`: Human readable name which can optionally be supplied.

Flags: `--async` (+3 more: `--help`)
