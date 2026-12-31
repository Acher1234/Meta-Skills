# `gcloud access-context-manager policies`

Manage Access Context Manager policies. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add IAM policy binding for an access policy.

```bash
gcloud access-context-manager policies add-iam-policy-binding [POLICY] --member --role
gcloud access-context-manager policies add-iam-policy-binding --member='user:test-user@gmail.com' --role='roles/notebooks.admin' accessPolicies/123
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…

Flags: `--condition`, `--condition-from-file`

### `create`  ⚠️ write

Create a new access policy.

```bash
gcloud access-context-manager policies create --organization --title
gcloud access-context-manager policies create --organization=organizations/ORGANIZATION_ID --title="My Policy"
gcloud access-context-manager policies create --organization=organizations/ORGANIZATION_ID --scopes=folders/FOLDER_ID --title="My Folder Policy"
```

- `--organization`: Parent organization for the access policies.
- `--title`: Short human-readable title of the access policy.
- `--scopes`: Folder or project on which this policy is applicable. You can specify only one…

Flags: `--async`

### `delete`  ⚠️ write

Delete an access policy.

```bash
gcloud access-context-manager policies delete [POLICY]
```

### `describe`

Show details about an access policy.

```bash
gcloud access-context-manager policies describe [POLICY]
```

### `get-iam-policy`

Get the IAM policy for an access policy.

```bash
gcloud access-context-manager policies get-iam-policy [POLICY]
gcloud access-context-manager policies get-iam-policy accessPolicies/1234
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List access policies.

```bash
gcloud access-context-manager policies list --organization
```

- `--organization`: ID of the organization or fully qualified identifier for the organization. To…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `remove-iam-policy-binding`  ⚠️ write

Remove IAM policy binding for an access policy.

```bash
gcloud access-context-manager policies remove-iam-policy-binding [POLICY] --member --role
gcloud access-context-manager policies remove-iam-policy-binding accessPolicies/123 --member='user:test-user@gmail.com' --role='roles/editor'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.

Flags: `--all`, `--condition`, `--condition-from-file`

### `set-iam-policy`  ⚠️ write

Set IAM policy for an access policy.

```bash
gcloud access-context-manager policies set-iam-policy [POLICY] POLICY_FILE
gcloud access-context-manager policies set-iam-policy accessPolicies/1234 policy.json
```

### `update`  ⚠️ write

Update an existing access policy.

```bash
gcloud access-context-manager policies update [POLICY]
```

Flags: `--title`
