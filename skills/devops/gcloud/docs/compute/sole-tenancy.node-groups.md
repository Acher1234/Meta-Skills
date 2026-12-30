# `gcloud compute sole-tenancy node-groups`

Read Compute Engine sole-tenancy node groups. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add IAM policy binding to a Compute Engine node group.

```bash
gcloud compute sole-tenancy node-groups add-iam-policy-binding NODE_GROUP --member --role
gcloud compute sole-tenancy node-groups add-iam-policy-binding my-node-group --zone=ZONE --member='user:test-user@gmail.com' --role='roles/compute.admin'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--zone`: The name of the Google Compute Engine zone. To set the `zone` attribute: *…

### `create`  ⚠️ write

Create a Compute Engine node group.

```bash
gcloud compute sole-tenancy node-groups create NAME --node-template --target-size
gcloud compute sole-tenancy node-groups create my-node-group --node-template=example-template --target-size=4
```

- `--node-template`: The name of the node template resource to be set for this node group.
- `--target-size`: The target initial number of nodes in the node group.
- `--zone`: Zone of the node group to operate on. If not specified and the `compute/zone`…

Flags: `--autoscaler-mode`, `--description`, `--maintenance-interval`, `--maintenance-policy`, `--maintenance-window-start-time`, `--max-nodes`, `--min-nodes`, `--share-setting`, `--share-with`

### `delete`  ⚠️ write

Delete a Compute Engine node group.

```bash
gcloud compute sole-tenancy node-groups delete NAME
gcloud compute sole-tenancy node-groups delete my-node-group
```

- `--zone`: Zone of the node group to operate on. If not specified and the `compute/zone`…

### `describe`

Describe a Compute Engine node group.

```bash
gcloud compute sole-tenancy node-groups describe NAME
gcloud compute sole-tenancy node-groups describe my-node-group
```

- `--zone`: Zone of the node group to operate on. If not specified and the `compute/zone`…

### `get-iam-policy`

Get the IAM policy for a Compute Engine node group.

```bash
gcloud compute sole-tenancy node-groups get-iam-policy NODE_GROUP
gcloud compute sole-tenancy node-groups get-iam-policy my-node-group --zone=ZONE
```

- `--zone`: The name of the Google Compute Engine zone. To set the `zone` attribute: *…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List Google Compute Engine node groups.

```bash
gcloud compute sole-tenancy node-groups list
gcloud compute sole-tenancy node-groups list
gcloud compute sole-tenancy node-groups list --uri
```

- `--uri`: Print a list of resource URIs instead of the default output, and change the…

Flags: `--filter`, `--limit`, `--page-size`, `--share-settings`, `--sort-by`

### `list-nodes`

List Compute Engine sole-tenant nodes present in a nodegroup.

```bash
gcloud compute sole-tenancy node-groups list-nodes NAME
gcloud compute sole-tenancy node-groups list-nodes my-node-group
```

- `--zone`: Zone of the node group to operate on. If not specified and the `compute/zone`…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `perform-maintenance`  ⚠️ write

Perform maintenance on nodes in a Compute Engine node group.

```bash
gcloud compute sole-tenancy node-groups perform-maintenance NAME --nodes
gcloud compute sole-tenancy node-groups perform-maintenance my-node-group --nodes=node-1,node-2 --start-time=2023-05-01T00:00:00.000-08:00
```

- `--nodes`: The names of the nodes to perform maintenance on.
- `--zone`: Zone of the node group to operate on. If not specified and the `compute/zone`…
- `--start-time`: The requested time for the maintenance window to start. The timestamp must be…

### `remove-iam-policy-binding`  ⚠️ write

Remove IAM policy binding from a Compute Engine node group.

```bash
gcloud compute sole-tenancy node-groups remove-iam-policy-binding NODE_GROUP --member --role
gcloud compute sole-tenancy node-groups remove-iam-policy-binding my-node-group --zone=ZONE --member='user:test-user@gmail.com' --role='roles/compute.admin'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--zone`: The name of the Google Compute Engine zone. To set the `zone` attribute: *…

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a Compute Engine node group.

```bash
gcloud compute sole-tenancy node-groups set-iam-policy NODE_GROUP POLICY_FILE
gcloud compute sole-tenancy node-groups set-iam-policy my-node-group --zone=ZONE policy.json
```

- `--zone`: The name of the Google Compute Engine zone. To set the `zone` attribute: *…

### `simulate-maintenance-event`  ⚠️ write

Simulate maintenance of a Compute Engine node group.

```bash
gcloud compute sole-tenancy node-groups simulate-maintenance-event NAME
gcloud compute sole-tenancy node-groups simulate-maintenance-event my-node-group --nodes=example-nodes
```

- `--zone`: Zone of the node group to operate on. If not specified and the `compute/zone`…
- `--nodes`: The names of the nodes to simulate maintenance event.

Flags: `--async`

### `test-iam-permissions`

Test IAM permissions for a Compute Engine node group.

```bash
gcloud compute sole-tenancy node-groups test-iam-permissions NODE_GROUP --permissions
gcloud compute sole-tenancy node-groups test-iam-permissions my-node-group --zone=ZONE --permissions=compute.nodeGroups.get
```

- `--permissions`: The permissions to test.
- `--zone`: The name of the Google Compute Engine zone. To set the `zone` attribute: *…

### `update`  ⚠️ write

Update a Compute Engine node group.

```bash
gcloud compute sole-tenancy node-groups update NAME
gcloud compute sole-tenancy node-groups update my-node-group --add-nodes=2
```

- `--zone`: Zone of the node group to operate on. If not specified and the `compute/zone`…
- `--add-nodes`: The number of nodes to add to the node group.

Flags: `--autoscaler-mode`, `--delete-nodes`, `--max-nodes`, `--min-nodes`, `--node-template`, `--share-setting`, `--share-with`
