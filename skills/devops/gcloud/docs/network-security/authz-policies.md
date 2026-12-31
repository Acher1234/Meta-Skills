# `gcloud network-security authz-policies`

Manage Network Security `AuthzPolicy` resources. Back to [index](index.md).

### `delete`  ⚠️ write

Delete an `AuthzPolicy` resource.

```bash
gcloud network-security authz-policies delete AUTHZ_POLICY
gcloud network-security authz-policies delete my-authz-policy --location=us-central1
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

Flags: `--async`

### `describe`

Describe an `AuthzPolicy` resource.

```bash
gcloud network-security authz-policies describe AUTHZ_POLICY
gcloud network-security authz-policies describe my-authz-policy --location=us-central1
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

### `import`  ⚠️ write

Import an `AuthzPolicy` resource.

```bash
gcloud network-security authz-policies import AUTHZ_POLICY
gcloud network-security authz-policies import my-authz-policy --source=my-authz-policy.yaml --location=us-central1
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--source`: Path to a YAML file containing the configuration export data. The YAML file…

Flags: `--async`

### `list`

List `AuthzPolicy` resources.

```bash
gcloud network-security authz-policies list --location
gcloud network-security authz-policies list --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
