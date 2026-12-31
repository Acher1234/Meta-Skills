# `gcloud logging views`

Manage log views. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add IAM policy binding to a log view.

```bash
gcloud logging views add-iam-policy-binding VIEW_ID --bucket --location --member --role
gcloud logging views add-iam-policy-binding my-view --member='user:my-user@gmail.com' --role='roles/my-role' --bucket=my-bucket --location=global
gcloud logging views add-iam-policy-binding my-view --member='user:my-user@gmail.com' --role='roles/my-role' --bucket=my-bucket --location=global --condition=expression=[expression],title=[title],description=[description]
```

- `--location`: Location of the bucket that contains the view.
- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--bucket`: ID of the bucket that contains the view.
- `--condition`: A condition to include in the binding. When the condition is explicitly…

Flags: `--billing-account`, `--condition-from-file`, `--folder`, `--organization`, `--project`

### `create`  ⚠️ write

Create a log view on a log bucket.

```bash
gcloud logging views create VIEW_ID --bucket --location
```

- `--location`: Location of the bucket that will hold the view.
- `--bucket`: ID of the bucket that will hold the view

Flags: `--billing-account`, `--description`, `--folder`, `--log-filter`, `--organization`, `--project`

### `delete`  ⚠️ write

Delete a view.

```bash
gcloud logging views delete VIEW_ID --bucket --location
gcloud logging views delete my-view --bucket=my-bucket --location=global
```

- `--location`: Location of the bucket.
- `--bucket`: ID of bucket

Flags: `--billing-account`, `--folder`, `--organization`, `--project`

### `describe`

Display information about a view.

```bash
gcloud logging views describe VIEW_ID --bucket --location
gcloud logging views describe my-view --bucket=my-bucket --location=global
```

- `--location`: Location of the bucket.
- `--bucket`: ID of bucket

Flags: `--billing-account`, `--folder`, `--organization`, `--project`

### `get-iam-policy`

Display the IAM policy for a view.

```bash
gcloud logging views get-iam-policy VIEW_ID --bucket --location
gcloud logging views get-iam-policy my-view --bucket=my-bucket --location=global
```

- `--location`: Location of the bucket that contains the view
- `--bucket`: ID of the bucket that holds the view.

Flags: `--billing-account`, `--folder`, `--organization`, `--project`

### `list`

List the defined views.

```bash
gcloud logging views list --bucket --location
gcloud logging views list
```

- `--location`: Location of the specified bucket
- `--bucket`: ID of bucket

Flags: `--billing-account`, `--filter`, `--folder`, `--limit`, `--organization`, `--page-size`, `--project`, `--sort-by`, `--uri`

### `remove-iam-policy-binding`  ⚠️ write

Remove IAM policy binding to a log view.

```bash
gcloud logging views remove-iam-policy-binding VIEW_ID --bucket --location --member --role
gcloud logging views remove-iam-policy-binding my-view --member='user:my-user@gmail.com' --role='roles/my-role' --bucket=my-bucket --location=global
gcloud logging views remove-iam-policy-binding my-view --member='user:my-user@gmail.com' --role='roles/my-role' --bucket=my-bucket --location=global --condition=expression=[expression],title=[title],description=[description]
```

- `--location`: Location of the bucket that contains the view.
- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--bucket`: ID of the bucket that contains the view.
- `--condition`: The condition of the binding that you want to remove. When the condition is…

Flags: `--all`, `--billing-account`, `--condition-from-file`, `--folder`, `--organization`, `--project`

### `set-iam-policy`  ⚠️ write

Set IAM policy for a view.

```bash
gcloud logging views set-iam-policy VIEW_ID POLICY_FILE --bucket --location
gcloud logging views set-iam-policy my-view /path/to/my_policy.json --bucket=my-bucket --location=global
```

- `--location`: Location of the bucket that contains the view.
- `--bucket`: ID of the bucket that contains the view.

Flags: `--billing-account`, `--folder`, `--organization`, `--project`

### `update`  ⚠️ write

Update a view.

```bash
gcloud logging views update VIEW_ID --bucket --location
gcloud logging views update my-view --bucket=my-bucket --location=global
```

- `--location`: Location of the bucket that contains the view.
- `--bucket`: ID of the bucket that holds the view

Flags: `--billing-account`, `--description`, `--folder`, `--log-filter`, `--organization`, `--project`
