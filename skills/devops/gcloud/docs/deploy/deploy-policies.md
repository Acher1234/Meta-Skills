# `gcloud deploy deploy-policies`

Create and manage Deploy Policy resources for Google Cloud Deploy. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add IAM policy binding for a Cloud Deploy Policy.

```bash
gcloud deploy deploy-policies add-iam-policy-binding DEPLOY_POLICY --member --role
gcloud deploy deploy-policies add-iam-policy-binding holiday-policy --region='us-central1' --member='user:test-user@gmail.com' --role='roles/clouddeploy.policyAdmin'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--region`: Location of the deploy policy. To set the `region` attribute: * provide the…

Flags: `--condition`, `--condition-from-file`

### `delete`  ⚠️ write

Delete a deploy policy.

```bash
gcloud deploy deploy-policies delete DEPLOY_POLICY
gcloud deploy deploy-policies delete test-policy --region=us-central1
```

- `--region`: Location of the deploy policy. To set the `region` attribute: * provide the…

Flags: `--async`

### `describe`

Show details about a deploy policy.

```bash
gcloud deploy deploy-policies describe DEPLOY_POLICY
gcloud deploy deploy-policies describe test-policy --region=us-central1
```

- `--region`: The Cloud region for the deploy policy. Alternatively, set the property…

### `export`

Returns the .yaml definition of the specified deploy policy.

```bash
gcloud deploy deploy-policies export DEPLOY_POLICY
gcloud deploy deploy-policies export test-policy --region=us-central1
```

- `--region`: The Cloud region for the deploy policy. Alternatively, set the property…

Flags: `--destination`

### `get-iam-policy`

Get the IAM policy for a Cloud Deploy Policy.

```bash
gcloud deploy deploy-policies get-iam-policy DEPLOY_POLICY
gcloud deploy deploy-policies get-iam-policy my-holiday-policy --region=us-central1
```

- `--region`: Location of the deploy policy. To set the `region` attribute: * provide the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `remove-iam-policy-binding`  ⚠️ write

Remove an IAM policy binding for a Cloud Deploy Policy.

```bash
gcloud deploy deploy-policies remove-iam-policy-binding DEPLOY_POLICY --member --role
gcloud deploy deploy-policies remove-iam-policy-binding holiday-policy --region='us-central1' --member='user:test-user@gmail.com' --role='roles/roles/clouddeploy.policyAdmin'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--region`: Location of the deploy policy. To set the `region` attribute: * provide the…

Flags: `--all`, `--condition`, `--condition-from-file`

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a Cloud Deploy Policy.

```bash
gcloud deploy deploy-policies set-iam-policy DEPLOY_POLICY POLICY_FILE
gcloud deploy deploy-policies set-iam-policy my-holiday-policy policy.json --region=us-central1
```

- `--region`: Location of the deploy policy. To set the `region` attribute: * provide the…
