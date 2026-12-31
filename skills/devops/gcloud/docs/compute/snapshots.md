# `gcloud compute snapshots`

List, describe, and delete Compute Engine snapshots. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add IAM policy binding to a Compute Engine snapshot.

```bash
gcloud compute snapshots add-iam-policy-binding SNAPSHOT_NAME --member --role
gcloud compute snapshots add-iam-policy-binding my-snapshot --member='user:test-user@gmail.com' --role='roles/compute.securityAdmin'
gcloud compute snapshots add-iam-policy-binding my-snapshot --member='user:test-user@gmail.com' --role='roles/compute.securityAdmin' --condition='expression=request.time < timestamp("2019-01-01T00:00:00Z"),title=expires_end_of_2018,description=Expires at midnight on 2018-12-31'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--condition`: A condition to include in the binding. When the condition is explicitly…

Flags: `--condition-from-file`

### `add-labels`  ⚠️ write

Add labels to Google Compute Engine snapshots.

```bash
gcloud compute snapshots add-labels SNAPSHOT_NAME --labels
gcloud compute snapshots add-labels example-snapshot --labels=k0=v0,k1=v1
gcloud compute snapshots list --filter='labels.k1:v2'
```

- `--labels`: A list of labels to add.

### `create`  ⚠️ write

Create Compute Engine snapshots.

```bash
gcloud compute snapshots create NAME
gcloud compute snapshots create my-snap --source-disk=my-disk --source-disk-zone=us-east1-a
```

- `--source-disk`: Source disk used to create the snapshot. To create a snapshot from a source…
- `--source-disk-zone`: Zone of the source disk to operate on. Overrides the default *compute/zone*…

Flags: `--async`, `--chain-name`, `--csek-key-file`, `--description`, `--guest-flush`, `--kms-key`, `--kms-key-service-account`, `--kms-keyring`, `--kms-location`, `--kms-project`, `--labels`, `--resource-manager-tags`, `--snapshot-type`, `--source-disk-for-recovery-checkpoint`, `--source-disk-for-recovery-checkpoint-region`, `--source-disk-key-file`, `--source-disk-region`, `--source-instant-snapshot`, `--source-instant-snapshot-key-file`, `--source-instant-snapshot-region` (+2 more: `--help`)

### `delete`  ⚠️ write

Delete Compute Engine snapshots.

```bash
gcloud compute snapshots delete SNAPSHOT_NAME …
gcloud compute snapshots delete snapshot-1 snapshot-2
gcloud compute snapshots list --filter="creationTimestamp<'2017-01-01'"
```

### `describe`

Describe a Compute Engine snapshot.

```bash
gcloud compute snapshots describe SNAPSHOT_NAME
gcloud compute snapshots list
gcloud compute snapshots describe SNAPSHOT_NAME --format="table(creationTimestamp, status, storageBytesStatus)"
```

### `get-iam-policy`

Get the IAM policy for a Compute Engine snapshot.

```bash
gcloud compute snapshots get-iam-policy SNAPSHOT_NAME
gcloud compute snapshots get-iam-policy my-snapshot
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List Google Compute Engine snapshots.

```bash
gcloud compute snapshots list [NAME …]
gcloud compute snapshots list
gcloud compute snapshots list --uri
```

- `--uri`: Print a list of resource URIs instead of the default output, and change the…

Flags: `--filter`, `--limit`, `--page-size`, `--regexp`, `--sort-by`

### `remove-iam-policy-binding`  ⚠️ write

Remove IAM policy binding from a Compute Engine snapshot.

```bash
gcloud compute snapshots remove-iam-policy-binding SNAPSHOT_NAME --member --role
gcloud compute snapshots remove-iam-policy-binding my-snapshot --member='user:test-user@gmail.com' --role='roles/compute.securityAdmin'
gcloud compute snapshots remove-iam-policy-binding my-snapshot --member='user:test-user@gmail.com' --role='roles/compute.securityAdmin' --condition='expression=request.time < timestamp("2019-01-01T00:00:00Z"),title=expires_end_of_2018,description=Expires at midnight on 2018-12-31'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--condition`: The condition of the binding that you want to remove. When the condition is…

Flags: `--all`, `--condition-from-file`

### `remove-labels`  ⚠️ write

Remove labels from Google Compute Engine snapshots.

```bash
gcloud compute snapshots remove-labels SNAPSHOT_NAME (--all \| --labels)
gcloud compute snapshots remove-labels example-snapshot --labels=k0,k1
gcloud compute snapshots list --filter='labels.k1:v2'
```

- `--all`: If set, removes all existing key-value labels from the specified resource.
- `--labels`: Comma-separated list of label keys to remove from the resource.

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a Compute Engine snapshot.

```bash
gcloud compute snapshots set-iam-policy SNAPSHOT_NAME POLICY_FILE
gcloud compute snapshots set-iam-policy my-snapshot policy.json
```

### `test-iam-permissions`

Test IAM permissions for a Compute Engine standard or archive snapshot.

```bash
gcloud compute snapshots test-iam-permissions SNAPSHOT_NAME --permissions
gcloud compute snapshots test-iam-permissions my-snapshot --permissions=compute.snapshots.get
```

- `--permissions`: The permissions to test.

### `update`  ⚠️ write

Update a Compute Engine snapshot.

```bash
gcloud compute snapshots update SNAPSHOT_NAME
gcloud compute snapshots update example-snapshot --update-labels=k0=value1,k1=value2 --remove-labels=k3
gcloud compute snapshots list --filter='labels.k1:value2'
```

- `--update-labels`: List of label KEY=VALUE pairs to update. If a label exists, its value is…
- `--remove-labels`: List of label keys to remove. If a label does not exist it is silently…

Flags:  (+1 more: `--help`)

### `update-kms-key`  ⚠️ write

Update the KMS key of a Compute Engine standard or archive snapshot.

```bash
gcloud compute snapshots update-kms-key SNAPSHOT_NAME
gcloud compute snapshots update-kms-key example-snapshot-1
gcloud compute snapshots update-kms-key example-snapshot-2 --kms-key=example-key --kms-keyring=example-key-ring --kms-location=global
```

- `--region`: The region of the snapshot to update.
- `--kms-key`: ID of the key or fully qualified identifier for the key. To set the `kms-key`…
- `--kms-keyring`: The KMS keyring of the key. To set the `kms-keyring` attribute: * provide the…
- `--kms-location`: The Google Cloud location for the key. To set the `kms-location` attribute: *…

Flags: `--kms-project`
