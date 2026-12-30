# `gcloud network-security gateway-security-policies rules`

Manage Network Security Gateway Security Policy Rules. Back to [index](index.md).

### `delete`  ⚠️ write

Delete Gateway Security Policy Rule.

```bash
gcloud network-security gateway-security-policies rules delete GATEWAY_SECURITY_POLICY_RULE
gcloud network-security gateway-security-policies rules delete my-rule --location={region} --gateway-security-policy={policy-name}
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--gateway-security-policy`: Id of the gateway security policy. To set the `gateway-security-policy`…

Flags: `--async`

### `export`

Export Gateway Security Policy Rule.

```bash
gcloud network-security gateway-security-policies rules export GATEWAY_SECURITY_POLICY_RULE
gcloud network-security gateway-security-policies rules export my-rule --destination=my-rule.yaml --location={region} --gateway-security-policy={policy-name}
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--destination`: Path to a YAML file where the configuration will be exported. The exported…
- `--gateway-security-policy`: Id of the gateway security policy. To set the `gateway-security-policy`…

### `import`  ⚠️ write

Import Gateway Security Policy Rule.

```bash
gcloud network-security gateway-security-policies rules import GATEWAY_SECURITY_POLICY_RULE
gcloud network-security gateway-security-policies rules import my-rule --source=my-rule.yaml --location={region} --gateway-security-policy={policy-name}
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--source`: Path to a YAML file containing the configuration export data. The YAML file…
- `--gateway-security-policy`: Id of the gateway security policy. To set the `gateway-security-policy`…

Flags: `--async`

### `list`

List Gateway Security Policy Rules.

```bash
gcloud network-security gateway-security-policies rules list --gateway-security-policy
gcloud network-security gateway-security-policies rules list --location={region} --gateway-security-policy={policy-name}
```

- `--gateway-security-policy`: ID of the gateway security policy or fully qualified identifier for the…
- `--location`: The location Id. To set the `location` attribute: * provide the argument…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
