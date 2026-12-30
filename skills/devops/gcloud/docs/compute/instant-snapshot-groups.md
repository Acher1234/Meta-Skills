# `gcloud compute instant-snapshot-groups`

Create, list and delete Compute Engine instant snapshot groups. Back to [index](index.md).

### `create`  ⚠️ write

Create a Compute Engine consistency group of instant snapshots.

```bash
gcloud compute instant-snapshot-groups create INSTANT_SNAPSHOT_GROUP_NAME --source-consistency-group
gcloud compute instant-snapshot-groups create my-instant-snapshot-group --zone us-east1-a --source-consistency-group=regions/us-east1/resourcePolicies/policy1
```

- `--source-consistency-group`: Specifies the source consistency group resource policy. The value should be…
- `--region`: Region of the instant snapshot group to create. If not specified, you might be…
- `--zone`: Zone of the instant snapshot group to create. If not specified and the…

### `delete`  ⚠️ write

Delete a Compute Engine consistency group of instant snapshots.

```bash
gcloud compute instant-snapshot-groups delete INSTANT_SNAPSHOT_GROUP_NAME …
```

- `--region`: Region of the instant snapshot groups to delete. If not specified, you might…
- `--zone`: Zone of the instant snapshot groups to delete. If not specified and the…

### `describe`

Describe a Compute Engine consistency group of instant snapshots.

```bash
gcloud compute instant-snapshot-groups describe INSTANT_SNAPSHOT_GROUP_NAME
gcloud compute instant-snapshot-groups describe instant-snapshot-group-1 --zone=us-east1-a
```

- `--region`: Region of the instant snapshot group to describe. If not specified, you might…
- `--zone`: Zone of the instant snapshot group to describe. If not specified and the…

### `list`

List Google Compute Engine instant snapshot groups.

```bash
gcloud compute instant-snapshot-groups list
gcloud compute instant-snapshot-groups list
gcloud compute instant-snapshot-groups list --uri
```

- `--uri`: Print a list of resource URIs instead of the default output, and change the…

Flags: `--filter`, `--limit`, `--page-size`, `--regions`, `--sort-by`, `--zones`

### `set-iam-policy`  ⚠️ write

Set the IAM policy binding for a Compute Engine instant snapshot group.

```bash
gcloud compute instant-snapshot-groups set-iam-policy INSTANT_SNAPSHOT_GROUP_NAME POLICY_FILE
gcloud compute instant-snapshot-groups set-iam-policy instant-snapshot-group-1 policy.json --zone=us-east1-a
```

- `--region`: Region of the instant snapshot group to set IAM policy. If not specified, you…
- `--zone`: Zone of the instant snapshot group to set IAM policy. If not specified and the…

### `test-iam-permissions`

Test IAM permissions for a Compute Engine instant snapshot group.

```bash
gcloud compute instant-snapshot-groups test-iam-permissions INSTANT_SNAPSHOT_GROUP_NAME --permissions
gcloud compute instant-snapshot-groups test-iam-permissions instant-snapshot-group-1 --zone=us-east1-a --permissions=compute.instantSnapshotGroups.get
```

- `--permissions`: Set of permissions to check for the resource.
- `--region`: Region of the instant snapshot group to test IAM permissions. If not…
- `--zone`: Zone of the instant snapshot group to test IAM permissions. If not specified…
