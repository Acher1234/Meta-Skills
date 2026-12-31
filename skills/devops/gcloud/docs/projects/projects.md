# `gcloud projects`

Create and manage project access policies. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add IAM policy binding for a project.

```bash
gcloud projects add-iam-policy-binding PROJECT_ID --member --role
gcloud projects add-iam-policy-binding example-project-id-1 --member='user:test-user@gmail.com' --role='roles/editor'
gcloud projects add-iam-policy-binding example-project-id-1 --member='serviceAccount:test-proj1@example.domain.com' --role='roles/editor'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…

Flags: `--condition`, `--condition-from-file`

### `create`  ⚠️ write

Create a new project.

```bash
gcloud projects create [PROJECT_ID]
```

Flags: `--enable-cloud-apis`, `--folder`, `--labels`, `--name`, `--organization`, `--set-as-default`, `--tags`

### `delete`  ⚠️ write

Delete a project.

```bash
gcloud projects delete PROJECT_ID_OR_NUMBER
```

### `describe`

Show metadata for a project.

```bash
gcloud projects describe PROJECT_ID_OR_NUMBER
```

### `get-ancestors`

Get the ancestors for a project.

```bash
gcloud projects get-ancestors PROJECT_ID
gcloud projects get-ancestors my-project
```

### `get-ancestors-iam-policy`

Get IAM policies for a project and its ancestors.

```bash
gcloud projects get-ancestors-iam-policy PROJECT_ID
```

Flags: `--filter`, `--include-deny`, `--limit`, `--page-size`, `--sort-by`

### `get-iam-policy`

Get IAM policy for a project.

```bash
gcloud projects get-iam-policy PROJECT_ID_OR_NUMBER
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List projects accessible by the active account.

```bash
gcloud projects list
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `remove-iam-policy-binding`  ⚠️ write

Remove IAM policy binding for a project.

```bash
gcloud projects remove-iam-policy-binding PROJECT_ID --member --role
gcloud projects remove-iam-policy-binding example-project-id-1 --member='user:test-user@gmail.com' --role='roles/editor'
gcloud projects remove-iam-policy-binding example-project-id-1 --member='allAuthenticatedUsers' --role='roles/editor'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.

Flags: `--all`, `--condition`, `--condition-from-file`

### `set-iam-policy`  ⚠️ write

Set IAM policy for a project.

```bash
gcloud projects set-iam-policy PROJECT_ID_OR_NUMBER POLICY_FILE
```

### `undelete`  ⚠️ write

Undelete a project.

```bash
gcloud projects undelete PROJECT_ID_OR_NUMBER
```

### `update`  ⚠️ write

Update the name of a project.

```bash
gcloud projects update PROJECT_ID --name
```

- `--name`: New name for the project.
