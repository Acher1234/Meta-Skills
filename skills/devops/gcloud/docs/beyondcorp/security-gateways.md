# `gcloud beyondcorp security-gateways`

Manage Security Gateway resources. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add an IAM policy binding to a security gateway.

```bash
gcloud beyondcorp security-gateways add-iam-policy-binding SECURITY_GATEWAY --member --role
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--location`: The location id. We support only global location. To set the `location`…

Flags: `--condition`, `--condition-from-file`

### `create`  ⚠️ write

Create securityGateways.

```bash
gcloud beyondcorp security-gateways create SECURITY_GATEWAY
gcloud beyondcorp security-gateways create
```

- `--location`: The location id of the securityGateway resource. We support only global…

Flags: `--async`, `--contextual-headers-output-type`, `--device-info-output-type`, `--dispatch-info-output-type`, `--display-name`, `--group-info-output-type`, `--hubs`, `--proxy-protocol-config-allowed-client-headers`, `--proxy-protocol-config-client-ip`, `--proxy-protocol-config-gateway-identity`, `--proxy-protocol-config-metadata-headers`, `--request-id`, `--resource-override-path`, `--service-discovery`, `--user-info-output-type`

### `delete`  ⚠️ write

Delete securityGateways.

```bash
gcloud beyondcorp security-gateways delete SECURITY_GATEWAY
gcloud beyondcorp security-gateways delete
```

- `--location`: The location id of the securityGateway resource. We support only global…

Flags: `--async`, `--request-id`, `--validate-only`

### `describe`

Describe securityGateways.

```bash
gcloud beyondcorp security-gateways describe SECURITY_GATEWAY
gcloud beyondcorp security-gateways describe
```

- `--location`: The location id of the securityGateway resource. We support only global…

### `get-iam-policy`

Get the IAM policy for a security gateway.

```bash
gcloud beyondcorp security-gateways get-iam-policy SECURITY_GATEWAY
gcloud beyondcorp security-gateways get-iam-policy my-security-gateway --project=consumer-project-id --location=global
```

- `--location`: The location id of the securityGateway resource. We support only global…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List securityGateways.

```bash
gcloud beyondcorp security-gateways list --location
gcloud beyondcorp security-gateways list
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `remove-iam-policy-binding`  ⚠️ write

Remove an IAM policy binding from a security gateway.

```bash
gcloud beyondcorp security-gateways remove-iam-policy-binding SECURITY_GATEWAY --member --role
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--location`: The location id. We support only global location. To set the `location`…

Flags: `--all`, `--condition`, `--condition-from-file`

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a security gateway.

```bash
gcloud beyondcorp security-gateways set-iam-policy SECURITY_GATEWAY POLICY_FILE
gcloud beyondcorp security-gateways set-iam-policy my-security-gateway policy.json --location=global
```

- `--location`: The location id of the securityGateway resource. We support only global…

### `update`  ⚠️ write

Update securityGateways.

```bash
gcloud beyondcorp security-gateways update SECURITY_GATEWAY
gcloud beyondcorp security-gateways update
```

- `--location`: The location id of the securityGateway resource. We support only global…

Flags: `--async`, `--contextual-headers-output-type`, `--device-info-output-type`, `--dispatch-info-output-type`, `--display-name`, `--group-info-output-type`, `--hubs`, `--proxy-protocol-config-allowed-client-headers`, `--proxy-protocol-config-client-ip`, `--proxy-protocol-config-gateway-identity`, `--proxy-protocol-config-metadata-headers`, `--request-id`, `--resource-override-path`, `--service-discovery`, `--user-info-output-type` (+11 more: `--help`)
