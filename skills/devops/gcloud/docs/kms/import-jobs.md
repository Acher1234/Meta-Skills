# `gcloud kms import-jobs`

Create and manage import jobs. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add IAM policy binding to a KMS import job.

```bash
gcloud kms import-jobs add-iam-policy-binding IMPORT_JOB --member --role
gcloud kms import-jobs add-iam-policy-binding frodo --keyring='fellowship' --location='global' --member='user:test-user@gmail.com' --role='roles/viewer'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--location`: The location of the resource. To set the `location` attribute: * provide the…
- `--keyring`: The containing keyring. To set the `keyring` attribute: * provide the argument…

### `create`  ⚠️ write

Create a new import job.

```bash
gcloud kms import-jobs create IMPORT_JOB --import-method --protection-level
```

- `--import-method`: The wrapping method to be used for incoming key material. For more information…
- `--protection-level`: Protection level of the import job. _PROTECTION_LEVEL_ must be one of:…
- `--location`: Location of the import job.

Flags: `--keyring`, `--single-tenant-hsm-instance`

### `describe`

Get metadata for a given import job.

```bash
gcloud kms import-jobs describe IMPORT_JOB
```

- `--location`: Location of the import job.

Flags: `--attestation-file`, `--keyring`

### `get-iam-policy`

Get the IAM policy for an import job.

```bash
gcloud kms import-jobs get-iam-policy IMPORT_JOB
gcloud kms import-jobs get-iam-policy --keyring=my-key-ring --location=my-location my-importjob
```

- `--location`: The location of the resource. To set the `location` attribute: * provide the…
- `--keyring`: The containing keyring. To set the `keyring` attribute: * provide the argument…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

Lists import jobs within a keyring.

```bash
gcloud kms import-jobs list
```

- `--location`: Location of the import job.

Flags: `--filter`, `--keyring`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `remove-iam-policy-binding`  ⚠️ write

Remove IAM policy binding for a KMS import job.

```bash
gcloud kms import-jobs remove-iam-policy-binding IMPORT_JOB --member --role
gcloud kms import-jobs remove-iam-policy-binding frodo --keyring='fellowship' --location='global' --member='user:test-user@gmail.com' --role='roles/viewer'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--location`: The location of the resource. To set the `location` attribute: * provide the…
- `--keyring`: The containing keyring. To set the `keyring` attribute: * provide the argument…

### `set-iam-policy`  ⚠️ write

Set the IAM policy binding for a KMS import job.

```bash
gcloud kms import-jobs set-iam-policy IMPORT_JOB POLICY_FILE
gcloud kms import-jobs set-iam-policy frodo policy.json --keyring=fellowship --location=global
```

- `--location`: The location of the resource. To set the `location` attribute: * provide the…
- `--keyring`: The containing keyring. To set the `keyring` attribute: * provide the argument…
