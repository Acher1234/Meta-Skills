# `gcloud deploy custom-target-types`

Create and manage Custom Target Type resources for Cloud Deploy. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add IAM policy binding for a Cloud Deploy Custom Target Type.

```bash
gcloud deploy custom-target-types add-iam-policy-binding CUSTOM_TARGET_TYPE --member --role
gcloud deploy custom-target-types add-iam-policy-binding my-custom-target-type --region='us-central1' --member='user:test-user@gmail.com' --role='roles/clouddeploy.customTargetTypeAdmin'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--region`: Location of the custom target type. To set the `region` attribute: * provide…

Flags: `--condition`, `--condition-from-file`

### `delete`  ⚠️ write

Delete a custom target type.

```bash
gcloud deploy custom-target-types delete CUSTOM_TARGET_TYPE
gcloud deploy custom-target-types delete test-custom-target-type --region=us-central1
```

- `--region`: Location of the custom target type. To set the `region` attribute: * provide…

Flags: `--async`

### `describe`

Show details for a custom target type.

```bash
gcloud deploy custom-target-types describe CUSTOM_TARGET_TYPE
gcloud deploy custom-target-types describe test-custom-target-type --region=us-central1
```

- `--region`: Location of the custom target type. To set the `region` attribute: * provide…

### `export`

Returns the .yaml definition of the specified custom target type.

```bash
gcloud deploy custom-target-types export CUSTOM_TARGET_TYPE
gcloud deploy custom-target-types export test-custom-target-type --region=us-central1
```

- `--region`: The Cloud region for the custom_target_type. Alternatively, set the property…

Flags: `--destination`

### `get-iam-policy`

Get the IAM policy for a Cloud Deploy Custom Target Type.

```bash
gcloud deploy custom-target-types get-iam-policy CUSTOM_TARGET_TYPE
gcloud deploy custom-target-types get-iam-policy my-custom-target-type --region=us-central1
```

- `--region`: Location of the custom target type. To set the `region` attribute: * provide…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List the custom target types.

```bash
gcloud deploy custom-target-types list
gcloud deploy custom-target-types list --region=us-central1
```

- `--region`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `remove-iam-policy-binding`  ⚠️ write

Remove an IAM policy binding for a Cloud Deploy Custom Target Type.

```bash
gcloud deploy custom-target-types remove-iam-policy-binding CUSTOM_TARGET_TYPE --member --role
gcloud deploy custom-target-types remove-iam-policy-binding my-custom-target-type --region='us-central1' --member='user:test-user@gmail.com' --role='roles/clouddeploy.customTargetTypeAdmin'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--region`: Location of the custom target type. To set the `region` attribute: * provide…

Flags: `--all`, `--condition`, `--condition-from-file`

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a Cloud Deploy Custom Target Type.

```bash
gcloud deploy custom-target-types set-iam-policy CUSTOM_TARGET_TYPE POLICY_FILE
gcloud deploy custom-target-types set-iam-policy my-custom-target-type policy.json --region=us-central1
```

- `--region`: Location of the custom target type. To set the `region` attribute: * provide…
