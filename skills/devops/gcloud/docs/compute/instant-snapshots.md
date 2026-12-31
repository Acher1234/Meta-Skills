# `gcloud compute instant-snapshots`

Create, list and delete Compute Engine instant snapshots. Back to [index](index.md).

### `add-labels`  ⚠️ write

Add labels to Google Compute Engine instant-snapshotss.

```bash
gcloud compute instant-snapshots add-labels INSTANT_SNAPSHOT_NAME --labels
gcloud compute instant-snapshots add-labels example-instant-snapshots --labels=k0=v0,k1=v1
gcloud compute instant-snapshots list --filter='labels.k1:v2'
```

- `--labels`: A list of labels to add.
- `--region`: Region of the instant snapshot to operate on. If not specified, you might be…
- `--zone`: Zone of the instant snapshot to operate on. If not specified and the…

### `create`  ⚠️ write

Create a Compute Engine instant snapshot.

```bash
gcloud compute instant-snapshots create INSTANT_SNAPSHOT_NAME --source-disk
gcloud compute instant-snapshots create my-instant-snap --source-disk=my-disk --zone=us-east1-a
```

- `--source-disk`: Source disk used to create the instant snapshot.
- `--region`: Region of the instant snapshot to create. If not specified, you might be…
- `--zone`: Zone of the instant snapshot to create. If not specified and the…

Flags: `--labels`, `--resource-manager-tags`

### `delete`  ⚠️ write

Delete a Compute Engine instant snapshot.

```bash
gcloud compute instant-snapshots delete INSTANT_SNAPSHOT_NAME …
gcloud compute instant-snapshots delete instant-snapshot-1 instant-snapshot-2
gcloud compute instant-snapshots list --filter="creationTimestamp<'2017-01-01'"
```

- `--region`: Region of the instant snapshots to delete. If not specified, you might be…
- `--zone`: Zone of the instant snapshots to delete. If not specified and the…

### `describe`

Describe a Compute Engine instant snapshot.

```bash
gcloud compute instant-snapshots describe INSTANT_SNAPSHOT_NAME
gcloud compute instant-snapshots describe instant-snapshot-1 --zone=us-east1-a
```

- `--region`: Region of the instant snapshot to describe. If not specified, you might be…
- `--zone`: Zone of the instant snapshot to describe. If not specified and the…

### `list`

List Google Compute Engine instant snapshots.

```bash
gcloud compute instant-snapshots list [NAME …]
gcloud compute instant-snapshots list
gcloud compute instant-snapshots list --uri
```

- `--uri`: Print a list of resource URIs instead of the default output, and change the…

Flags: `--filter`, `--limit`, `--page-size`, `--regexp`, `--regions`, `--sort-by`, `--zones`

### `set-iam-policy`  ⚠️ write

Set the IAM policy binding for a Compute Engine instant snapshot.

```bash
gcloud compute instant-snapshots set-iam-policy INSTANT_SNAPSHOT_NAME POLICY_FILE
gcloud compute instant-snapshots set-iam-policy my-instant-snapshot policy.json --zone=ZONE
gcloud compute instant-snapshots set-iam-policy my-instant-snapshot policy.json --region=REGION
```

- `--zone`: Zone of the instant snapshot to set the IAM policy on. If not specified and…
- `--region`: Region of the instant snapshot to set the IAM policy on. If not specified, you…
