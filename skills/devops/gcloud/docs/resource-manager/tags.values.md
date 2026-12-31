# `gcloud resource-manager tags values`

Create and manipulate TagValues. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Adds a policy binding to the IAM policy of a TagValue.

```bash
gcloud resource-manager tags values add-iam-policy-binding RESOURCE_NAME --member --role
gcloud resource-manager tags values add-iam-policy-binding tagValues/111 --member='user:test-user@gmail.com' --role='roles/editor'
gcloud resource-manager tags values add-iam-policy-binding 456/env/dev --member='user:test-user@gmail.com' --role='roles/resourcemanager.tagUser'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…

Flags: `--condition`, `--condition-from-file`

### `create`  ⚠️ write

Creates a TagValue resource.

```bash
gcloud resource-manager tags values create SHORT_NAME --parent
gcloud resource-manager tags values create test --parent=123/env --description=description
gcloud resource-manager tags values create test --parent=tagKeys/456 --description=description
```

- `--parent`: Parent of the TagValue in either in the form of tagKeys/{id} or…
- `--description`: User-assigned description of the TagKey or TagValue. Must not exceed 256…

Flags: `--async`

### `delete`  ⚠️ write

Deletes the specified TagValue resource.

```bash
gcloud resource-manager tags values delete RESOURCE_NAME
gcloud resource-manager tags values delete tagValues/123
gcloud resource-manager tags values delete 456/env/dev
```

Flags: `--async`

### `describe`

Describes a TagValue resource.

```bash
gcloud resource-manager tags values describe RESOURCE_NAME
gcloud resource-manager tags values describe tagValues/123
gcloud resource-manager tags values describe 456/env/dev
```

### `get-iam-policy`

Gets the IAM policy for a TagValue resource.

```bash
gcloud resource-manager tags values get-iam-policy RESOURCE_NAME
gcloud resource-manager tags values get-iam-policy tagValues/123
gcloud resource-manager tags values get-iam-policy 456/env/dev
```

### `list`

Lists TagValues under the specified parent resource.

```bash
gcloud resource-manager tags values list --parent
```

- `--parent`: Parent of the TagValue in either in the form of tagKeys/{id} or…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `remove-iam-policy-binding`  ⚠️ write

Removes a policy binding from the IAM policy of a TagValue.

```bash
gcloud resource-manager tags values remove-iam-policy-binding RESOURCE_NAME --member --role
gcloud resource-manager tags values remove-iam-policy-binding tagValues/111 --member='user:test-user@gmail.com' --role='roles/editor'
gcloud resource-manager tags values remove-iam-policy-binding 456/env/dev --member='user:test-user@gmail.com' --role='roles/resourcemanager.tagUser'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.

Flags: `--all`, `--condition`, `--condition-from-file`

### `set-iam-policy`  ⚠️ write

Sets IAM policy for a TagValue resource.

```bash
gcloud resource-manager tags values set-iam-policy RESOURCE_NAME POLICY_FILE
gcloud resource-manager tags values set-iam-policy tagValues/111 /path/to/my_policy.yaml
gcloud resource-manager tags values set-iam-policy 456/env/dev /path/to/my_policy.json
```

### `update`  ⚠️ write

Updates the specified TagValue resource's description.

```bash
gcloud resource-manager tags values update RESOURCE_NAME
gcloud resource-manager tags values update tagValues/123 --description="foobar"
gcloud resource-manager tags values update 465/env/dev --description="foobar"
```

- `--description`: User-assigned description of the TagKey or TagValue. Must not exceed 256…

Flags: `--async`
