# `gcloud compute disks bulk`

Manipulate multiple Compute Engine disks with single command executions. Back to [index](index.md).

### `create`  ⚠️ write

Create multiple Compute Engine disks or a consistency group of instant snapshots.

```bash
gcloud compute disks bulk create (--region \| --zone)
gcloud compute disks bulk create --source-consistency-group-policy=projects/example-project/regions/us-central1/resourcePolicies/example-group-policy --zone=us-central1-a
```

- `--region`: Target region of the created disks, which currently must be the same as the…
- `--zone`: Target zone of the created disks, which currently must be the same as the…
- `--source-consistency-group-policy`: URL of the format regions/<REGION>/resourcePolicies/<RESOURCE_POLICY> of the…

Flags: `--source-instant-snapshot-group`, `--source-instant-snapshot-group-region`, `--source-instant-snapshot-group-zone`

### `set-labels`  ⚠️ write

Add or remove labels on multiple Compute Engine disks.

```bash
gcloud compute disks bulk set-labels (--source)
gcloud compute disks bulk set-labels --zone=us-central1-a --disks=disk-1,disk-2 --labels=env=production,team=sre
gcloud compute disks bulk set-labels --zone=europe-west1-b --disks=disk-3,disk-4 --labels=''
```

- `--source`: Path to a JSON file containing a list of disk label update requests. Each…
- `--zone`: Zone of the disk to update labels. If not specified and the `compute/zone`…
- `--disks`: Comma-separated list of disk names to update.
- `--labels`: List of label KEY=VALUE pairs to set on all specified disks.
