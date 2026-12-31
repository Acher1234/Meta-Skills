# `gcloud deploy targets`

Create and manage Target resources for Cloud Deploy. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add IAM policy binding for a Cloud Deploy target.

```bash
gcloud deploy targets add-iam-policy-binding TARGET --member --role
gcloud deploy targets add-iam-policy-binding my-target --region='us-central1' --member='user:test-user@gmail.com' --role='roles/clouddeploy.operator'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--region`: Location of the target. To set the `region` attribute: * provide the argument…

Flags: `--condition`, `--condition-from-file`

### `delete`  ⚠️ write

Deletes a Cloud Deploy target.

```bash
gcloud deploy targets delete TARGET
gcloud deploy targets delete test-target --region=us-central1
```

- `--region`: The Cloud region for the target. Alternatively, set the property…

### `describe`

Describes details specific to the individual target, delivery pipeline qualified.

```bash
gcloud deploy targets describe TARGET
gcloud deploy targets describe test --delivery-pipeline=test-pipeline --region=us-central1
```

- `--region`: The Cloud region for the target. Alternatively, set the property…
- `--delivery-pipeline`: The name of the Cloud Deploy delivery pipeline

Flags: `--list-all-pipelines`, `--skip-pipeline-lookup`

### `export`

Returns the .yaml definition of the specified target.

```bash
gcloud deploy targets export TARGET
gcloud deploy targets export test-target --region=us-central1
```

- `--region`: The Cloud region for the target. Alternatively, set the property…

Flags: `--destination`

### `get-iam-policy`

Get the IAM policy for a Cloud Deploy target.

```bash
gcloud deploy targets get-iam-policy TARGET
gcloud deploy targets get-iam-policy my-target --region=us-central1
```

- `--region`: Location of the target. To set the `region` attribute: * provide the argument…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List Cloud Deploy targets.

```bash
gcloud deploy targets list
gcloud deploy targets list --region=us-central1
```

- `--region`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `redeploy`  ⚠️ write

Redeploy the last release to a target.

```bash
gcloud deploy targets redeploy TARGET --delivery-pipeline
gcloud deploy targets redeploy prod --delivery-pipeline=test-pipeline --region=us-central1
```

- `--delivery-pipeline`: The name of the Cloud Deploy delivery pipeline
- `--region`: The Cloud region for the target. Alternatively, set the property…

Flags: `--annotations`, `--description`, `--labels`, `--override-deploy-policies`, `--rollout-id`, `--starting-phase-id`

### `remove-iam-policy-binding`  ⚠️ write

Remove an IAM policy binding for a Cloud Deploy target.

```bash
gcloud deploy targets remove-iam-policy-binding TARGET --member --role
gcloud deploy targets remove-iam-policy-binding my-target --region='us-central1' --member='user:test-user@gmail.com' --role='roles/clouddeploy.operator'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--region`: Location of the target. To set the `region` attribute: * provide the argument…

Flags: `--all`, `--condition`, `--condition-from-file`

### `rollback`  ⚠️ write

Rollbacks a target to a prior rollout.

```bash
gcloud deploy targets rollback TARGET --delivery-pipeline
gcloud deploy targets rollback prod --delivery-pipeline=test-pipeline --region=us-central1
```

- `--delivery-pipeline`: The name of the Cloud Deploy delivery pipeline
- `--region`: The Cloud region for the target. Alternatively, set the property…

Flags: `--annotations`, `--description`, `--labels`, `--override-deploy-policies`, `--release`, `--rollout-id`, `--starting-phase-id`

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a Cloud Deploy target.

```bash
gcloud deploy targets set-iam-policy TARGET POLICY_FILE
gcloud deploy targets set-iam-policy my-target policy.json --region=us-central1
```

- `--region`: Location of the target. To set the `region` attribute: * provide the argument…
