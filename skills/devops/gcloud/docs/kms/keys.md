# `gcloud kms keys`

Create and manage keys. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add IAM policy binding for a kms key.

```bash
gcloud kms keys add-iam-policy-binding KEY --member --role
gcloud kms keys add-iam-policy-binding frodo --keyring='fellowship' --location='global' --member='user:test-user@gmail.com' --role='roles/editor'
gcloud kms keys add-iam-policy-binding frodo --keyring='fellowship' --location='global' --member='user:test-user@gmail.com' --role='roles/cloudkms.signer' --condition='expression=request.time < timestamp("2019-01-01T00:00:00Z"),title=expires_end_of_2018,description=Expires at midnight on 2018-12-31'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--location`: The location of the resource. To set the `location` attribute: * provide the…
- `--keyring`: The containing keyring. To set the `keyring` attribute: * provide the argument…
- `--condition`: A condition to include in the binding. When the condition is explicitly…

Flags: `--condition-from-file`

### `create`  ⚠️ write

Create a new key.

```bash
gcloud kms keys create KEY --purpose
```

- `--purpose`: The "purpose" of the key. _PURPOSE_ must be one of: *aes-wrapping*,…
- `--location`: The Google Cloud location for the key. To set the `location` attribute: *…

Flags: `--allowed-access-reasons`, `--crypto-key-backend`, `--default-algorithm`, `--destroy-scheduled-duration`, `--hsm-trusted-wrapping`, `--import-only`, `--keyring`, `--labels`, `--next-rotation-time`, `--protection-level`, `--rotation-period`, `--skip-initial-version-creation`

### `delete`  ⚠️ write

Delete a key.

```bash
gcloud kms keys delete KEY
```

- `--location`: Location of the key.

Flags: `--keyring`

### `describe`

Get metadata for a given key.

```bash
gcloud kms keys describe KEY
```

- `--location`: The Google Cloud location for the key. To set the `location` attribute: *…

Flags: `--keyring`

### `get-iam-policy`

Get the IAM policy for a key.

```bash
gcloud kms keys get-iam-policy KEY
```

- `--location`: The Google Cloud location for the key. To set the `location` attribute: *…

Flags: `--filter`, `--keyring`, `--limit`, `--page-size`, `--sort-by`

### `list`

List the keys within a keyring.

```bash
gcloud kms keys list --keyring
```

- `--keyring`: ID of the keyring or fully qualified identifier for the keyring. To set the…
- `--location`: The Google Cloud location for the keyring. To set the `location` attribute: *…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `remove-iam-policy-binding`  ⚠️ write

Remove IAM policy binding for a kms key.

```bash
gcloud kms keys remove-iam-policy-binding KEY --member --role
gcloud kms keys remove-iam-policy-binding frodo --keyring='fellowship' --location='global' --member='user:test-user@gmail.com' --role='roles/editor'
gcloud kms keys remove-iam-policy-binding frodo --keyring='fellowship' --location='global' --member='user:test-user@gmail.com' --role='roles/cloudkms.signer' --condition='expression=request.time < timestamp("2019-01-01T00:00:00Z"),title=expires_end_of_2018,description=Expires at midnight on 2018-12-31'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--location`: The location of the resource. To set the `location` attribute: * provide the…
- `--keyring`: The containing keyring. To set the `keyring` attribute: * provide the argument…
- `--condition`: The condition of the binding that you want to remove. When the condition is…

Flags: `--all`, `--condition-from-file`

### `remove-rotation-schedule`  ⚠️ write

Remove the rotation schedule for a key.

```bash
gcloud kms keys remove-rotation-schedule KEY
```

- `--location`: The Google Cloud location for the key. To set the `location` attribute: *…

Flags: `--keyring`

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a key.

```bash
gcloud kms keys set-iam-policy KEY POLICY_FILE
```

- `--location`: The Google Cloud location for the key. To set the `location` attribute: *…

Flags: `--keyring`

### `set-primary-version`  ⚠️ write

Set the primary version of a key.

```bash
gcloud kms keys set-primary-version KEY --version
```

- `--version`: Version to make primary.
- `--location`: The Google Cloud location for the key. To set the `location` attribute: *…

Flags: `--keyring`

### `set-rotation-schedule`  ⚠️ write

Update the rotation schedule for a key.

```bash
gcloud kms keys set-rotation-schedule KEY
```

- `--location`: The Google Cloud location for the key. To set the `location` attribute: *…

Flags: `--keyring`, `--next-rotation-time`, `--rotation-period`

### `update`  ⚠️ write

Update a key.

```bash
gcloud kms keys update KEY
```

- `--location`: The Google Cloud location for the key. To set the `location` attribute: *…

Flags: `--allowed-access-reasons`, `--default-algorithm`, `--keyring`, `--next-rotation-time`, `--primary-version`, `--rotation-period` (+5 more: `--help`)
