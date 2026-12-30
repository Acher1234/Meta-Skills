# `gcloud deploy delivery-pipelines`

Create and manage Delivery Pipeline resources for Cloud Deploy. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add IAM policy binding for a Cloud Deploy delivery pipeline.

```bash
gcloud deploy delivery-pipelines add-iam-policy-binding [DELIVERY_PIPELINE] --member --role
gcloud deploy delivery-pipelines add-iam-policy-binding my-pipeline --region='us-central1' --member='user:test-user@gmail.com' --role='roles/clouddeploy.operator'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--region`: Location of the delivery_pipeline. To set the `region` attribute: * provide…

Flags: `--condition`, `--condition-from-file`

### `delete`  ⚠️ write

Delete a delivery pipeline.

```bash
gcloud deploy delivery-pipelines delete [DELIVERY_PIPELINE]
gcloud deploy delivery-pipelines delete test-pipeline --region=us-central1
gcloud deploy delivery-pipelines delete test-pipeline --region=us-central1 --force
```

- `--region`: Location of the delivery_pipeline. To set the `region` attribute: * provide…
- `--force`: If true, the delivery pipeline with sub-resources will be deleted and its…

Flags: `--async`

### `describe`

Show details about a delivery pipeline.

```bash
gcloud deploy delivery-pipelines describe [DELIVERY_PIPELINE]
gcloud deploy delivery-pipelines describe test-pipeline --region=us-central1
```

- `--region`: The Cloud region for the delivery_pipeline. Alternatively, set the property…

### `export`

Returns the .yaml definition of the specified delivery pipeline.

```bash
gcloud deploy delivery-pipelines export [DELIVERY_PIPELINE]
gcloud deploy delivery-pipelines export test-pipeline --region=us-central1
```

- `--region`: The Cloud region for the delivery_pipeline. Alternatively, set the property…

Flags: `--destination`

### `get-iam-policy`

Get the IAM policy for a Cloud Deploy delivery pipeline.

```bash
gcloud deploy delivery-pipelines get-iam-policy [DELIVERY_PIPELINE]
gcloud deploy delivery-pipelines get-iam-policy my-pipeline --region=us-central1
```

- `--region`: Location of the delivery_pipeline. To set the `region` attribute: * provide…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List Cloud Deploy delivery pipelines.

```bash
gcloud deploy delivery-pipelines list
gcloud deploy delivery-pipelines list --region=us-central1
```

- `--region`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `remove-iam-policy-binding`  ⚠️ write

Remove an IAM policy binding for a Cloud Deploy delivery pipeline.

```bash
gcloud deploy delivery-pipelines remove-iam-policy-binding [DELIVERY_PIPELINE] --member --role
gcloud deploy delivery-pipelines remove-iam-policy-binding my-pipeline --region='us-central1' --member='user:test-user@gmail.com' --role='roles/clouddeploy.operator'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--region`: Location of the delivery_pipeline. To set the `region` attribute: * provide…

Flags: `--all`, `--condition`, `--condition-from-file`

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a Cloud Deploy delivery pipeline.

```bash
gcloud deploy delivery-pipelines set-iam-policy [DELIVERY_PIPELINE] POLICY_FILE
gcloud deploy delivery-pipelines set-iam-policy my-pipeline policy.json --region=us-central1
```

- `--region`: Location of the delivery_pipeline. To set the `region` attribute: * provide…
