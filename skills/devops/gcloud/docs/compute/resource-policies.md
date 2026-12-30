# `gcloud compute resource-policies`

Manage Compute Engine Resource Policies. Back to [index](index.md).

### `delete`  ⚠️ write

Delete a Compute Engine resource policy.

```bash
gcloud compute resource-policies delete NAME
gcloud compute resource-policies delete my-resource-policy --region=REGION
```

- `--region`: Region of the resource policy to operate on. If not specified, you might be…

### `describe`

Describe a Compute Engine resource policy.

```bash
gcloud compute resource-policies describe NAME
gcloud compute resource-policies describe my-resource-policy --region=REGION
```

- `--region`: Region of the resource policy to operate on. If not specified, you might be…

### `get-iam-policy`

Get the IAM policy for a Compute Engine resource policy.

```bash
gcloud compute resource-policies get-iam-policy RESOURCE_POLICY
gcloud compute resource-policies get-iam-policy my-policy --region=REGION
```

- `--region`: The name of the Google Compute Engine region. To set the `region` attribute: *…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List Google Compute Engine resource policies.

```bash
gcloud compute resource-policies list
gcloud compute resource-policies list
gcloud compute resource-policies list --uri
```

- `--uri`: Print a list of resource URIs instead of the default output, and change the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a Compute Engine resource policy.

```bash
gcloud compute resource-policies set-iam-policy RESOURCE_POLICY POLICY_FILE
gcloud compute resource-policies set-iam-policy my-policy --region=REGION policy.json
```

- `--region`: The name of the Google Compute Engine region. To set the `region` attribute: *…

### `test-iam-permissions`

Test IAM permissions for a Compute Engine resource policy.

```bash
gcloud compute resource-policies test-iam-permissions RESOURCE_POLICY --permissions
gcloud compute resource-policies test-iam-permissions my-resource-policy --region=REGION --permissions=compute.resourcePolicies.get
```

- `--permissions`: The permissions to test.
- `--region`: The name of the Google Compute Engine region. To set the `region` attribute: *…
