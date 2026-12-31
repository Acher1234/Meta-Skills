# `gcloud secrets`

Manage secrets on Google Cloud. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add IAM policy binding to a secret.

```bash
gcloud secrets add-iam-policy-binding SECRET --member --role
gcloud secrets add-iam-policy-binding my-secret --member='user:test-user@gmail.com' --role='roles/secretmanager.secretAccessor'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--condition`, `--condition-from-file`

### `create`  ⚠️ write

Create a new secret.

```bash
gcloud secrets create SECRET
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--data-file`, `--expire-time`, `--kms-key-name`, `--labels`, `--locations`, `--next-rotation-time`, `--regional-kms-key-name`, `--replication-policy`, `--replication-policy-file`, `--rotation-period`, `--secret-type`, `--set-annotations`, `--tags`, `--topics`, `--ttl`, `--version-destroy-ttl`

### `delete`  ⚠️ write

Delete a secret.

```bash
gcloud secrets delete SECRET
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--etag`

### `describe`

Describe a secret's metadata.

```bash
gcloud secrets describe SECRET
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

### `enable-managed-rotation`  ⚠️ write

Enable managed rotation for a secret.

```bash
gcloud secrets enable-managed-rotation SECRET --instance-id --username --location
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--instance-id`: The Cloud SQL instance ID.
- `--username`: The database username.

Flags: `--password`

### `get-iam-policy`

Get the IAM policy for the secret.

```bash
gcloud secrets get-iam-policy SECRET
gcloud secrets get-iam-policy my-secret
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List all secret names.

```bash
gcloud secrets list
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `remove-iam-policy-binding`  ⚠️ write

Remove IAM policy binding for a secret.

```bash
gcloud secrets remove-iam-policy-binding SECRET --member --role
gcloud secrets remove-iam-policy-binding my-secret --member='user:test-user@gmail.com' --role='roles/viewer'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--all`, `--condition`, `--condition-from-file`

### `rotate-secret`  ⚠️ write

Rotate a secret.

```bash
gcloud secrets rotate-secret SECRET --location
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

### `set-iam-policy`

Set the IAM policy binding for a secret.

```bash
gcloud secrets set-iam-policy SECRET POLICY_FILE
gcloud secrets set-iam-policy my-secret policy.json
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

### `update`  ⚠️ write

Update a secret's metadata.

```bash
gcloud secrets update SECRET
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--etag`, `--expire-time`, `--next-rotation-time`, `--regional-kms-key-name`, `--rotation-period`, `--ttl`, `--version-destroy-ttl` (+18 more: `--help`)
