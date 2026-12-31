# `gcloud kms keyrings`

Create and manage keyrings. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add IAM policy binding for a kms keyring.

```bash
gcloud kms keyrings add-iam-policy-binding KEYRING --member --role
gcloud kms keyrings add-iam-policy-binding fellowship --location='global' --member='user:test-user@gmail.com' --role='roles/editor'
gcloud kms keyrings add-iam-policy-binding fellowship --location='global' --member='user:test-user@gmail.com' --role='roles/cloudkms.signer' --condition='expression=request.time < timestamp("2019-01-01T00:00:00Z"),title=expires_end_of_2018,description=Expires at midnight on 2018-12-31'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--location`: The location of the resource. To set the `location` attribute: * provide the…
- `--condition`: A condition to include in the binding. When the condition is explicitly…

Flags: `--condition-from-file`

### `create`  ⚠️ write

Create a new keyring.

```bash
gcloud kms keyrings create KEYRING
```

- `--location`: The Google Cloud location for the keyring. To set the `location` attribute: *…

### `delete`  ⚠️ write

Delete a keyring.

```bash
gcloud kms keyrings delete KEYRING
```

- `--location`: The Google Cloud location for the keyring. To set the `location` attribute: *…

### `describe`

Get metadata for a keyring.

```bash
gcloud kms keyrings describe KEYRING
```

- `--location`: The Google Cloud location for the keyring. To set the `location` attribute: *…

### `get-iam-policy`

Get the IAM policy for a keyring.

```bash
gcloud kms keyrings get-iam-policy KEYRING
```

- `--location`: Location of the keyring.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List keyrings within a location.

```bash
gcloud kms keyrings list --location
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `remove-iam-policy-binding`  ⚠️ write

Remove IAM policy binding for a kms keyring.

```bash
gcloud kms keyrings remove-iam-policy-binding KEYRING --member --role
gcloud kms keyrings remove-iam-policy-binding fellowship --location='global' --member='user:test-user@gmail.com' --role='roles/cloudkms.signer'
gcloud kms keyrings remove-iam-policy-binding fellowship --location='global' --member='user:test-user@gmail.com' --role='roles/cloudkms.signer' --condition='expression=request.time < timestamp("2019-01-01T00:00:00Z"),title=expires_end_of_2018,description=Expires at midnight on 2018-12-31'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--location`: The location of the resource. To set the `location` attribute: * provide the…
- `--condition`: The condition of the binding that you want to remove. When the condition is…

Flags: `--all`, `--condition-from-file`

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a keyring.

```bash
gcloud kms keyrings set-iam-policy KEYRING POLICY_FILE
```

- `--location`: Location of the keyring.
