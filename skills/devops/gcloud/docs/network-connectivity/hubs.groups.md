# `gcloud network-connectivity hubs groups`

Manage Network Connectivity Center groups. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add an IAM policy binding to the IAM policy of a group resource.

```bash
gcloud network-connectivity hubs groups add-iam-policy-binding GROUP --member --role
gcloud network-connectivity hubs groups add-iam-policy-binding my-group --member="user:username@gmail.com" --role="roles/networkconnectivity.groupUser" --hub="my-hub"
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--hub`: Id of the hub. To set the `hub` attribute: * provide the argument `group` on…

### `describe`

Describe a group.

```bash
gcloud network-connectivity hubs groups describe GROUP
gcloud network-connectivity hubs groups describe my-group
```

Flags: `--hub`

### `get-iam-policy`

Get the IAM policy for a group resource.

```bash
gcloud network-connectivity hubs groups get-iam-policy GROUP
gcloud network-connectivity hubs groups get-iam-policy my-group --hub="my-hub"
```

- `--hub`: Id of the hub. To set the `hub` attribute: * provide the argument `group` on…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List groups.

```bash
gcloud network-connectivity hubs groups list
gcloud network-connectivity hubs groups list --hub=-
gcloud network-connectivity hubs groups list --hub=my-hub
```

- `--hub`: ID of the hub or fully qualified identifier for the hub. To set the `hub`…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `remove-iam-policy-binding`  ⚠️ write

Remove an IAM policy binding from the IAM policy of a group resource.

```bash
gcloud network-connectivity hubs groups remove-iam-policy-binding GROUP --member --role
gcloud network-connectivity hubs groups remove-iam-policy-binding my-group --member="user:username@gmail.com" --role="roles/networkconnectivity.groupUser" --hub="my-hub"
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--hub`: Id of the hub. To set the `hub` attribute: * provide the argument `group` on…

### `set-iam-policy`  ⚠️ write

Set the IAM policy of a group resource.

```bash
gcloud network-connectivity hubs groups set-iam-policy GROUP POLICY_FILE
gcloud network-connectivity hubs groups set-iam-policy my-group policy.json --hub="my-hub"
```

- `--hub`: Id of the hub. To set the `hub` attribute: * provide the argument `group` on…

### `update`  ⚠️ write

Update a group.

```bash
gcloud network-connectivity hubs groups update GROUP
gcloud network-connectivity hubs groups update my-group --hub=my-hub --description="new group description"
gcloud network-connectivity hubs groups update my-group --hub=my-hub --add-auto-accept-projects=my-project
```

- `--hub`: The hub Id. To set the `hub` attribute: * provide the argument `group` on the…
- `--description`: New description of the group.
- `--add-auto-accept-projects`: Append the given values to the current auto-accept projects.

Flags: `--async` (+5 more: `--help`)
