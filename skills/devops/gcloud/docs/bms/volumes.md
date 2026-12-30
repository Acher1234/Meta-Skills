# `gcloud bms volumes`

Manage bare metal volumes in Bare Metal Solution. Back to [index](index.md).

### `describe`

Describe a Bare Metal Solution volume.

```bash
gcloud bms volumes describe VOLUME
gcloud bms volumes describe my-volume --project=my-project --region=us-central1
```

- `--region`: Region of the resource. To set the `region` attribute: * provide the argument…

### `list`

List Bare Metal Solution volumes in a project.

```bash
gcloud bms volumes list
gcloud bms volumes list --region=us-central1
gcloud bms volumes list
```

- `--region`: ID of the region or fully qualified identifier for the region. To set the…

Flags: `--filter`, `--limit`

### `rename`  ⚠️ write

Rename a Bare Metal Solution volume.

```bash
gcloud bms volumes rename VOLUME --new-name
gcloud bms volumes rename my-volume --new-name=my-new-volume-name --region=us-central1 --project=bms-example-project
```

- `--new-name`: New volume name for renaming an already existing volume.
- `--region`: Region of the resource. To set the `region` attribute: * provide the argument…

### `restore`  ⚠️ write

Restore a Bare Metal Solution boot volume from an existing snapshot.

```bash
gcloud bms volumes restore VOLUME --snapshot
gcloud bms volumes restore my-boot-volume --region=us-central1 --snapshot=my-snapshot
```

- `--snapshot`: Name of the snapshot to restore.
- `--region`: Region of the resource. To set the `region` attribute: * provide the argument…

Flags: `--async`

### `snapshot`  ⚠️ write

Create a snapshot of a Bare Metal Solution boot volume.

```bash
gcloud bms volumes snapshot VOLUME --description --snapshot-name
gcloud bms volumes snapshot my-boot-volume --region=us-central1 --snapshot-name=my-snapshot
```

- `--description`: Textual description of the created snapshot.
- `--snapshot-name`: Name to assign to the created snapshot.
- `--region`: Region of the resource. To set the `region` attribute: * provide the argument…

### `update`  ⚠️ write

Update a Bare Metal Solution volume.

```bash
gcloud bms volumes update VOLUME
gcloud bms volumes update my-volume --update-labels=key1=value1
gcloud bms volumes update my-volume --clear-labels
```

- `--region`: Region of the resource. To set the `region` attribute: * provide the argument…
- `--update-labels`: List of label KEY=VALUE pairs to update. If a label exists, its value is…
- `--clear-labels`: Remove all labels. If `--update-labels` is also specified then…

Flags: `--async` (+1 more: `--help`)
