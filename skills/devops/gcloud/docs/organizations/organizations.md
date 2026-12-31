# `gcloud organizations`

Create and manage Google Cloud Platform Organizations. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add IAM policy binding for an organization.

```bash
gcloud organizations add-iam-policy-binding ORGANIZATION --member --role
gcloud organizations add-iam-policy-binding example-organization-id-1 --member='user:test-user@example.com' --role='roles/editor'
gcloud organizations add-iam-policy-binding example-organization-id-1 --member='serviceAccount:my-iam-account@my-project.iam.gserviceaccount.com' --role='roles/editor'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…

Flags: `--condition`, `--condition-from-file`

### `describe`

Show metadata for an organization.

```bash
gcloud organizations describe ORGANIZATION_ID
gcloud organizations describe 3589215982
gcloud organizations describe example.com
```

### `get-iam-policy`

Get IAM policy for an organization.

```bash
gcloud organizations get-iam-policy ORGANIZATION_ID
gcloud organizations get-iam-policy 123456789
gcloud organizations get-iam-policy example.com
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List organizations accessible by the active account.

```bash
gcloud organizations list
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `remove-iam-policy-binding`  ⚠️ write

Remove IAM policy binding for an organization.

```bash
gcloud organizations remove-iam-policy-binding ORGANIZATION --member --role
gcloud organizations remove-iam-policy-binding example-organization-id-1 --member='user:test-user@gmail.com' --role='roles/editor'
gcloud organizations remove-iam-policy-binding example-organization-id-1 --member='allAuthenticatedUsers' --role='roles/editor'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.

Flags: `--all`, `--condition`, `--condition-from-file`

### `set-iam-policy`  ⚠️ write

Set IAM policy for an organization.

```bash
gcloud organizations set-iam-policy ORGANIZATION_ID POLICY_FILE
gcloud organizations set-iam-policy 123456789 policy.json
gcloud organizations set-iam-policy example.com policy.json
```
