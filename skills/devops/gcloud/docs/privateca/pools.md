# `gcloud privateca pools`

Manage CA pools. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add IAM policy binding for a CA pool.

```bash
gcloud privateca pools add-iam-policy-binding POOL --member --role
gcloud privateca pools add-iam-policy-binding my-pool --location='us-west1' --member='user:test-user@gmail.com' --role='roles/privateca.certificateManager'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--location`: The location of the CA Pool. To set the `location` attribute: * provide the…

Flags: `--condition`, `--condition-from-file`

### `create`  ⚠️ write

Create a new CA Pool.

```bash
gcloud privateca pools create CA_POOL
```

- `--location`: The location of the CA_POOL. To set the `location` attribute: * provide the…

Flags: `--encryption-key`, `--issuance-policy`, `--labels`, `--publish-ca-cert`, `--publish-crl`, `--publishing-encoding-format`, `--tier`

### `delete`  ⚠️ write

Delete a CA pool.

```bash
gcloud privateca pools delete CA_POOL
```

- `--location`: The location of the CA_POOL. To set the `location` attribute: * provide the…

Flags: `--ignore-dependent-resources`

### `describe`

Get metadata for a CA pool.

```bash
gcloud privateca pools describe POOL
gcloud privateca pools describe my-pool --location=us-west1
```

- `--location`: The location of the CA Pool. To set the `location` attribute: * provide the…

### `get-ca-certs`

Get the root CA certs for all active CAs in the CA pool.

```bash
gcloud privateca pools get-ca-certs CA_POOL --output-file
```

- `--output-file`: The path where the concatenated PEM certificates will be written. This will…
- `--location`: The location of the CA_POOL. To set the `location` attribute: * provide the…

### `get-iam-policy`

Get the IAM policy for a CA pool.

```bash
gcloud privateca pools get-iam-policy POOL
gcloud privateca pools get-iam-policy my-pool --location=us-west1
```

- `--location`: The location of the CA Pool. To set the `location` attribute: * provide the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List CA pools within a project.

```bash
gcloud privateca pools list
```

- `--location`: Location of the CA pools. If this is not specified, CA pools across all…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `remove-iam-policy-binding`  ⚠️ write

Remove IAM policy binding for a CA pool.

```bash
gcloud privateca pools remove-iam-policy-binding POOL --member --role
gcloud privateca pools remove-iam-policy-binding my-pool --location=us-west1 --member='user:test-user@gmail.com' --role='roles/privateca.certificateManager'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--location`: The location of the CA Pool. To set the `location` attribute: * provide the…

Flags: `--all`, `--condition`, `--condition-from-file`

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a CA pool.

```bash
gcloud privateca pools set-iam-policy POOL POLICY_FILE
gcloud privateca pools set-iam-policy my-pool policy.json --location=us-west1
```

- `--location`: The location of the CA Pool. To set the `location` attribute: * provide the…

### `update`  ⚠️ write

Update an existing CA Pool.

```bash
gcloud privateca pools update CA_POOL
```

- `--location`: The location of the CA_POOL. To set the `location` attribute: * provide the…

Flags: `--encryption-key`, `--issuance-policy`, `--publish-ca-cert`, `--publish-crl`, `--publishing-encoding-format` (+3 more: `--help`)
