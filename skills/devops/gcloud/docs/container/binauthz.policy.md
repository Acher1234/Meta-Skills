# `gcloud container binauthz policy`

Create and manage Google Binary Authorization policies. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add IAM policy binding to a Binary Authorization policy.

```bash
gcloud container binauthz policy add-iam-policy-binding --member --role
gcloud container binauthz policy add-iam-policy-binding --member='user:test-user@gmail.com' --role='roles/binaryauthorization.attestationAuthoritiesEditor'
gcloud container binauthz policy add-iam-policy-binding --member='user:test-user@gmail.com' --role='roles/binaryauthorization.attestationAuthoritiesEditor' --condition='expression=request.time < timestamp("2019-01-01T00:00:00Z"),title=expires_end_of_2018,description=Expires at midnight on 2018-12-31'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--condition`: A condition to include in the binding. When the condition is explicitly…

Flags: `--condition-from-file`

### `export`

Export the Binary Authorization policy for the current project.

```bash
gcloud container binauthz policy export
```

### `get-iam-policy`

Get the IAM policy for a Binary Authorization policy.

```bash
gcloud container binauthz policy get-iam-policy
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `import`  ⚠️ write

Import a Binary Authorization policy to the current project.

```bash
gcloud container binauthz policy import POLICY_FILE
```

Flags: `--strict-validation`

### `remove-iam-policy-binding`  ⚠️ write

Remove IAM policy binding of a Binary Authorization policy.

```bash
gcloud container binauthz policy remove-iam-policy-binding --member --role
gcloud container binauthz policy remove-iam-policy-binding --member='user:test-user@gmail.com' --role='roles/binaryauthorization.attestationAuthoritiesEditor'
gcloud container binauthz policy remove-iam-policy-binding --member='user:test-user@gmail.com' --role='roles/binaryauthorization.attestationAuthoritiesEditor' --condition='expression=request.time < timestamp("2019-01-01T00:00:00Z"),title=expires_end_of_2018,description=Expires at midnight on 2018-12-31'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--condition`: The condition of the binding that you want to remove. When the condition is…

Flags: `--all`, `--condition-from-file`

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a Binary Authorization policy.

```bash
gcloud container binauthz policy set-iam-policy POLICY_FILE
```
