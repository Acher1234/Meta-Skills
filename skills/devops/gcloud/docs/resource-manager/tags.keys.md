# `gcloud resource-manager tags keys`

Create and manipulate TagKeys. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Adds a policy binding to the IAM policy of a TagKey.

```bash
gcloud resource-manager tags keys add-iam-policy-binding RESOURCE_NAME --member --role
gcloud resource-manager tags keys add-iam-policy-binding tagKeys/123 --member='user:test-user@gmail.com' --role='roles/editor'
gcloud resource-manager tags keys add-iam-policy-binding 456/env --member='user:test-user@gmail.com' --role='roles/resourcemanager.tagUser'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…

Flags: `--condition`, `--condition-from-file`

### `create`  ⚠️ write

Creates a TagKey resource under the specified tag parent.

```bash
gcloud resource-manager tags keys create SHORT_NAME --parent
```

- `--parent`: Parent of the TagKey in the form of organizations/{org_id}.

Flags: `--allowed-values-regex`, `--async`, `--description`, `--purpose`, `--purpose-data`

### `delete`  ⚠️ write

Deletes the specified TagKey resource.

```bash
gcloud resource-manager tags keys delete RESOURCE_NAME
gcloud resource-manager tags keys delete tagKeys/123
gcloud resource-manager tags keys delete 456/env
```

Flags: `--async`

### `describe`

Describes a TagKey resource.

```bash
gcloud resource-manager tags keys describe RESOURCE_NAME
gcloud resource-manager tags keys describe tagkeys/123
gcloud resource-manager tags keys describe 456/env
```

### `get-iam-policy`

Gets the IAM policy for a TagKey resource.

```bash
gcloud resource-manager tags keys get-iam-policy RESOURCE_NAME
gcloud resource-manager tags keys get-iam-policy tagKeys/123
gcloud resource-manager tags keys get-iam-policy 456/env
```

### `list`

Lists TagKeys under the specified parent resource.

```bash
gcloud resource-manager tags keys list --parent
```

- `--parent`: Parent of the TagKey in the form of organizations/{org_id}.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `remove-iam-policy-binding`  ⚠️ write

Removes a policy binding from the IAM policy of a TagKey.

```bash
gcloud resource-manager tags keys remove-iam-policy-binding RESOURCE_NAME --member --role
gcloud resource-manager tags keys remove-iam-policy-binding tagKeys/123 --member='user:test-user@gmail.com' --role='roles/editor'
gcloud resource-manager tags keys remove-iam-policy-binding 456/env --member='user:test-user@gmail.com' --role='roles/resourcemanager.tagUser'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.

Flags: `--all`, `--condition`, `--condition-from-file`

### `set-iam-policy`  ⚠️ write

Sets IAM policy for a TagKey resource.

```bash
gcloud resource-manager tags keys set-iam-policy RESOURCE_NAME POLICY_FILE
gcloud resource-manager tags keys set-iam-policy tagKeys/123 /path/to/my_policy.yaml
gcloud resource-manager tags keys set-iam-policy 456/env /path/to/my_policy.json
```

### `update`  ⚠️ write

Updates the specified TagKey resource's description.

```bash
gcloud resource-manager tags keys update RESOURCE_NAME
gcloud resource-manager tags keys update tagKeys/123 --description=foobar --allowed-values-regex=.*
gcloud resource-manager tags keys update 456/env --description=foobar --allowed-values-regex=.*
```

- `--description`: User-assigned description of the TagKey or TagValue. Must not exceed 256…
- `--allowed-values-regex`: User-assigned regex of allowed short names of TagValues under a TagKey.

Flags: `--async`
