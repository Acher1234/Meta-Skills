# `gcloud filestore instances snapshots`

Create and manage Filestore snapshots. Back to [index](index.md).

### `create`  ⚠️ write

Create a Filestore snapshot.

```bash
gcloud filestore instances snapshots create SNAPSHOT --instance (--instance-location \| --instance-region)
gcloud filestore instances snapshots create my-snapshot --instance=my-instance --instance-region=us-central1
```

- `--instance-location`: Location of the Filestore instance.
- `--instance`: Name of the Filestore instance that you want to create a snapshot of.
- `--instance-region`: Region of the Filestore instance.

Flags: `--async`, `--description`, `--labels`

### `delete`  ⚠️ write

Delete a Filestore snapshot.

```bash
gcloud filestore instances snapshots delete SNAPSHOT --instance (--instance-location \| --instance-region)
gcloud filestore instances snapshots delete my-snapshot --instance=my-instance --instance-region=us-central1
```

- `--instance-location`: Location of the Filestore instance.
- `--instance`: Name of the Filestore instance the snapshot belongs to.
- `--instance-region`: Region of the Filestore instance.

Flags: `--async`

### `describe`

Display information about a Filestore snapshot.

```bash
gcloud filestore instances snapshots describe SNAPSHOT --instance (--instance-location \| --instance-region)
gcloud filestore instances snapshots describe my-snapshot --instance=my-instance --instance-region=us-central1
```

- `--instance-location`: Location of the Filestore instance.
- `--instance`: Name of the Filestore instance the snapshot belongs to.
- `--instance-region`: Region of the Filestore instance.

### `list`

List Filestore snapshots.

```bash
gcloud filestore instances snapshots list --instance (--instance-location \| --instance-region)
gcloud filestore instances snapshots list --instance=my-instance --instance-region=us-central1 --limit=5
```

- `--instance-location`: Location of the Filestore instance.
- `--instance`: Name of the Filestore instance the snapshot belongs to.
- `--instance-region`: Region of the Filestore instance.
- `--limit`: Maximum number of resources to list. The default is *unlimited*. This flag…

Flags: `--filter`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update the description or labels of a Filestore snapshot.

```bash
gcloud filestore instances snapshots update SNAPSHOT --instance (--instance-location \| --instance-region)
gcloud filestore instances snapshots update my-snapshot --instance=my-instance --instance-region=us-central1 --description="A new description."
```

- `--instance-location`: Location of the Filestore instance.
- `--instance`: Name of the Filestore instance the snapshot belongs to.
- `--instance-region`: Region of the Filestore instance.
- `--description`: Description of the snapshot.

Flags: `--async` (+3 more: `--help`)
