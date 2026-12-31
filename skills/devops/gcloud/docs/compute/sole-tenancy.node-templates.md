# `gcloud compute sole-tenancy node-templates`

Read and manage Compute Engine sole-tenancy node templates. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add IAM policy binding to a Compute Engine node template.

```bash
gcloud compute sole-tenancy node-templates add-iam-policy-binding NODE_TEMPLATE --member --role
gcloud compute sole-tenancy node-templates add-iam-policy-binding my-node-template --region=REGION --member='user:test-user@gmail.com' --role='roles/compute.admin'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--region`: The name of the Google Compute Engine region. To set the `region` attribute: *…

### `create`  ⚠️ write

Create a Compute Engine node template.

```bash
gcloud compute sole-tenancy node-templates create NAME (--node-requirements \| --node-type)
gcloud compute sole-tenancy node-templates create my-node-template --node-type=n1-node-96-624
```

- `--node-requirements`: The requirements for nodes. Google Compute Engine will automatically choose a…
- `--node-type`: The node type to use for nodes in node groups using this template. The type of…
- `--region`: Region of the node templates to operate on. If not specified, you might be…

Flags: `--accelerator`, `--cpu-overcommit-type`, `--description`, `--disk`, `--node-affinity-labels`, `--server-binding`

### `delete`  ⚠️ write

Delete a Compute Engine node template.

```bash
gcloud compute sole-tenancy node-templates delete NAME
gcloud compute sole-tenancy node-templates delete my-node-template
```

- `--region`: Region of the node templates to operate on. If not specified, you might be…

### `describe`

Describe a Compute Engine node template.

```bash
gcloud compute sole-tenancy node-templates describe NAME
gcloud compute sole-tenancy node-templates describe my-node-template
```

- `--region`: Region of the node templates to operate on. If not specified, you might be…

### `get-iam-policy`

Get the IAM Policy for a Compute Engine node template.

```bash
gcloud compute sole-tenancy node-templates get-iam-policy NODE_TEMPLATE
gcloud compute sole-tenancy node-templates get-iam-policy my-node-template --region=REGION
```

- `--region`: The name of the Google Compute Engine region. To set the `region` attribute: *…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List Google Compute Engine node templates.

```bash
gcloud compute sole-tenancy node-templates list
gcloud compute sole-tenancy node-templates list
gcloud compute sole-tenancy node-templates list --uri
```

- `--uri`: Print a list of resource URIs instead of the default output, and change the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `remove-iam-policy-binding`  ⚠️ write

Remove IAM policy binding from a Compute Engine node template.

```bash
gcloud compute sole-tenancy node-templates remove-iam-policy-binding NODE_TEMPLATE --member --role
gcloud compute sole-tenancy node-templates remove-iam-policy-binding my-node-template --region=REGION --member='user:test-user@gmail.com' --role='roles/compute.admin'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--region`: The name of the Google Compute Engine region. To set the `region` attribute: *…

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a Compute Engine node template.

```bash
gcloud compute sole-tenancy node-templates set-iam-policy NODE_TEMPLATE POLICY_FILE
gcloud compute sole-tenancy node-templates set-iam-policy my-node-template --region=REGION policy.json
```

- `--region`: The name of the Google Compute Engine region. To set the `region` attribute: *…

### `test-iam-permissions`

Test IAM permissions for a Compute Engine sole-tenancy node template.

```bash
gcloud compute sole-tenancy node-templates test-iam-permissions NODE_TEMPLATE --permissions
gcloud compute sole-tenancy node-templates test-iam-permissions my-node-template --region=REGION --permissions=compute.nodeTemplates.get
```

- `--permissions`: Permissions to be tested.
- `--region`: The name of the Google Compute Engine region. To set the `region` attribute: *…
