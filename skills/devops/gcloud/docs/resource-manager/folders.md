# `gcloud resource-manager folders`

Manage Cloud Folders. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add IAM policy binding for a folder.

```bash
gcloud resource-manager folders add-iam-policy-binding FOLDER --member --role
gcloud resource-manager folders add-iam-policy-binding folder-id --member='user:test-user@gmail.com' --role='roles/editor'
gcloud resource-manager folders add-iam-policy-binding folder-id --member='user:test-user@gmail.com' --role='roles/storage.objectAdmin' --condition='expression=request.time < timestamp("2019-01-01T00:00:00Z"),title=expires_end_of_2018,description=Expires at midnight on 2018-12-31'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--condition`: A condition to include in the binding. When the condition is explicitly…

Flags: `--condition-from-file`

### `create`  ⚠️ write

Create a new folder.

```bash
gcloud resource-manager folders create --display-name
```

- `--display-name`: Friendly display name to use for the new folder.

Flags: `--async`, `--folder`, `--organization`, `--tags`

### `delete`  ⚠️ write

Delete a folder.

```bash
gcloud resource-manager folders delete FOLDER_ID
```

### `describe`

Show metadata for a folder.

```bash
gcloud resource-manager folders describe FOLDER_ID
```

### `get-ancestors-iam-policy`

Get IAM policies for a folder and its ancestors.

```bash
gcloud resource-manager folders get-ancestors-iam-policy FOLDER_ID
```

Flags: `--filter`, `--include-deny`, `--limit`, `--page-size`, `--sort-by`

### `get-iam-policy`

Get IAM policy for a folder.

```bash
gcloud resource-manager folders get-iam-policy FOLDER_ID
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List folders accessible by the active account.

```bash
gcloud resource-manager folders list
```

Flags: `--filter`, `--folder`, `--limit`, `--organization`, `--page-size`, `--sort-by`, `--uri`

### `move`  ⚠️ write

Move a folder to a new position within the same organization.

```bash
gcloud resource-manager folders move FOLDER_ID
```

Flags: `--async`, `--folder`, `--organization`

### `remove-iam-policy-binding`  ⚠️ write

Remove IAM policy binding for a folder.

```bash
gcloud resource-manager folders remove-iam-policy-binding FOLDER --member --role
gcloud resource-manager folders remove-iam-policy-binding folder-id --member='user:test-user@gmail.com' --role='roles/editor'
gcloud resource-manager folders remove-iam-policy-binding folder-id --member='user:test-user@gmail.com' --role='roles/storage.objectAdmin' --condition='expression=request.time < timestamp("2019-01-01T00:00:00Z"),title=expires_end_of_2018,description=Expires at midnight on 2018-12-31'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--condition`: The condition of the binding that you want to remove. When the condition is…

Flags: `--all`, `--condition-from-file`

### `set-iam-policy`  ⚠️ write

Set IAM policy for a folder.

```bash
gcloud resource-manager folders set-iam-policy FOLDER_ID POLICY_FILE
```

### `undelete`  ⚠️ write

Undelete a folder.

```bash
gcloud resource-manager folders undelete FOLDER_ID
```

### `update`  ⚠️ write

Update the display name of a folder.

```bash
gcloud resource-manager folders update FOLDER_ID --display-name
```

- `--display-name`: New display name for the folder (unique under the same parent).
