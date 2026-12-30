# `gcloud ai-platform models`

AI Platform Models commands. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add IAM policy binding for a model.

```bash
gcloud ai-platform models add-iam-policy-binding MODEL --member --role
gcloud ai-platform models add-iam-policy-binding my_model --member='user:test-user@gmail.com' --role='roles/ml.admin'
gcloud ai-platform models add-iam-policy-binding my_model --member='serviceAccount:test-proj1@example.domain.com' --role='roles/ml.admin'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--region`: Google Cloud region of the regional endpoint to use for this command. For the…

### `create`  ⚠️ write

Create a new AI Platform model.

```bash
gcloud ai-platform models create MODEL
```

- `--region`: Google Cloud region of the regional endpoint to use for this command. If you…

Flags: `--description`, `--enable-logging`, `--labels`, `--regions`

### `delete`  ⚠️ write

Delete an existing AI Platform model.

```bash
gcloud ai-platform models delete MODEL
```

- `--region`: Google Cloud region of the regional endpoint to use for this command. For the…

### `describe`

Describe an existing AI Platform model.

```bash
gcloud ai-platform models describe MODEL
```

- `--region`: Google Cloud region of the regional endpoint to use for this command. For the…

### `get-iam-policy`

Get the IAM policy for a model.

```bash
gcloud ai-platform models get-iam-policy MODEL
```

- `--region`: Google Cloud region of the regional endpoint to use for this command. For the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List existing AI Platform models.

```bash
gcloud ai-platform models list
```

- `--region`: Google Cloud region of the regional endpoint to use for this command. For the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `remove-iam-policy-binding`  ⚠️ write

Remove IAM policy binding for a model.

```bash
gcloud ai-platform models remove-iam-policy-binding MODEL --member --role
gcloud ai-platform models remove-iam-policy-binding my_model --member='user:test-user@gmail.com' --role='roles/ml.admin'
gcloud ai-platform models remove-iam-policy-binding my_model --member='allAuthenticatedUsers' --role='roles/ml.admin'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--region`: Google Cloud region of the regional endpoint to use for this command. For the…

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a model.

```bash
gcloud ai-platform models set-iam-policy MODEL POLICY_FILE
```

- `--region`: Google Cloud region of the regional endpoint to use for this command. For the…

### `update`  ⚠️ write

Update an existing AI Platform model.

```bash
gcloud ai-platform models update MODEL
```

- `--region`: Google Cloud region of the regional endpoint to use for this command. For the…

Flags: `--description` (+3 more: `--help`)
