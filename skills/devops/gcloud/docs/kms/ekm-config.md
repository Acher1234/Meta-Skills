# `gcloud kms ekm-config`

Update and retrieve the EkmConfig. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add IAM policy binding to an EkmConfig.

```bash
gcloud kms ekm-config add-iam-policy-binding --location --member --role
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…

Flags: `--condition`, `--condition-from-file`

### `describe`

Describe the EkmConfig.

```bash
gcloud kms ekm-config describe --location
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

### `get-iam-policy`

Get the IAM policy for an EkmConfig.

```bash
gcloud kms ekm-config get-iam-policy --location
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `remove-iam-policy-binding`  ⚠️ write

Remove IAM policy binding from an EkmConfig.

```bash
gcloud kms ekm-config remove-iam-policy-binding --location --member --role
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.

Flags: `--all`, `--condition`, `--condition-from-file`

### `set-iam-policy`  ⚠️ write

Set the IAM policy for an EkmConfig.

```bash
gcloud kms ekm-config set-iam-policy POLICY_FILE --location
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

### `update`  ⚠️ write

Update the EkmConfig.

```bash
gcloud kms ekm-config update --location
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--default-ekm-connection`
