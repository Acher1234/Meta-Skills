# `gcloud network-security authorization-policies`

Manage Network Security AuthorizationPolicies. Back to [index](index.md).

### `delete`  ⚠️ write

Delete authorization policy.

```bash
gcloud network-security authorization-policies delete AUTHORIZATION_POLICY
gcloud network-security authorization-policies delete my-authz-policy --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

Flags: `--async`

### `export`

Export authorization policy.

```bash
gcloud network-security authorization-policies export AUTHORIZATION_POLICY
gcloud network-security authorization-policies export my-authz-policy --destination=my-authz-policy.yaml --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--destination`: Path to a YAML file where the configuration will be exported. The exported…

### `import`  ⚠️ write

Import authorization policy.

```bash
gcloud network-security authorization-policies import AUTHORIZATION_POLICY
gcloud network-security authorization-policies import my-authz-policy --source=my-authz-policy.yaml --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--source`: Path to a YAML file containing the configuration export data. The YAML file…

Flags: `--async`

### `list`

List authorization policies.

```bash
gcloud network-security authorization-policies list --location
gcloud network-security authorization-policies list --location=global
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
