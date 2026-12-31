# `gcloud beyondcorp security-gateways applications`

Manage Application resources. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add an IAM policy binding to a security gateway application.

```bash
gcloud beyondcorp security-gateways applications add-iam-policy-binding APPLICATION --member --role
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--location`: The location id. We support only global location. To set the `location`…

Flags: `--condition`, `--condition-from-file`, `--security-gateway`

### `create`  ⚠️ write

Create applications.

```bash
gcloud beyondcorp security-gateways applications create APPLICATION
gcloud beyondcorp security-gateways applications create
```

- `--location`: The location id of the application resource. We support only global location.…

Flags: `--async`, `--display-name`, `--endpoint-matchers`, `--request-id`, `--schema`, `--security-gateway`, `--upstreams`

### `delete`  ⚠️ write

Delete applications.

```bash
gcloud beyondcorp security-gateways applications delete APPLICATION
gcloud beyondcorp security-gateways applications delete
```

- `--location`: The location id of the application resource. We support only global location.…

Flags: `--async`, `--request-id`, `--security-gateway`, `--validate-only`

### `describe`

Describe applications.

```bash
gcloud beyondcorp security-gateways applications describe APPLICATION
gcloud beyondcorp security-gateways applications describe
```

- `--location`: The location id of the application resource. We support only global location.…

Flags: `--security-gateway`

### `get-iam-policy`

Get the IAM policy for a security gateway application.

```bash
gcloud beyondcorp security-gateways applications get-iam-policy APPLICATION
gcloud beyondcorp security-gateways applications get-iam-policy my-security-gateway-application --project=consumer-project-id --location=global
```

- `--location`: The location id of the application resource. We support only global location.…

Flags: `--filter`, `--limit`, `--page-size`, `--security-gateway`, `--sort-by`

### `list`

List applications.

```bash
gcloud beyondcorp security-gateways applications list --security-gateway
gcloud beyondcorp security-gateways applications list
```

- `--security-gateway`: ID of the securityGateway or fully qualified identifier for the…
- `--location`: The location id of the securityGateway resource. We support only global…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `remove-iam-policy-binding`  ⚠️ write

Remove an IAM policy binding from a security gateway application.

```bash
gcloud beyondcorp security-gateways applications remove-iam-policy-binding APPLICATION --member --role
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--location`: The location id. We support only global location. To set the `location`…

Flags: `--all`, `--condition`, `--condition-from-file`, `--security-gateway`

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a security gateway application.

```bash
gcloud beyondcorp security-gateways applications set-iam-policy APPLICATION POLICY_FILE
gcloud beyondcorp security-gateways applications set-iam-policy my-security-gateway-application policy.json --location=global
```

- `--location`: The location id of the application resource. We support only global location.…

Flags: `--security-gateway`

### `update`  ⚠️ write

Update applications.

```bash
gcloud beyondcorp security-gateways applications update APPLICATION
gcloud beyondcorp security-gateways applications update
```

- `--location`: The location id of the application resource. We support only global location.…

Flags: `--async`, `--display-name`, `--endpoint-matchers`, `--request-id`, `--schema`, `--security-gateway`, `--upstreams` (+6 more: `--help`)
