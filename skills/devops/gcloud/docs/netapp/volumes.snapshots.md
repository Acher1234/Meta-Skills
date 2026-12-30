# `gcloud netapp volumes snapshots`

Create and manage Cloud NetApp Volume Snapshots. Back to [index](index.md).

### `create`  ⚠️ write

Create a Cloud NetApp Volume Snapshot.

```bash
gcloud netapp volumes snapshots create SNAPSHOT
gcloud netapp volumes snapshots create NAME --location=us-central1 --volume=vol1
```

- `--location`: The location of the snapshot. To set the `location` attribute: * provide the…
- `--volume`: ID of the volume or fully qualified identifier for the volume. To set the…

Flags: `--async`, `--description`, `--labels`

### `delete`  ⚠️ write

Delete a Cloud NetApp Volume Snapshot.

```bash
gcloud netapp volumes snapshots delete SNAPSHOT
gcloud netapp volumes snapshots delete NAME --location=us-central1 --volume=vol1
gcloud netapp volumes snapshots delete NAME --location=us-central1 --volume=vol1 --async
```

- `--location`: The location of the snapshot. To set the `location` attribute: * provide the…
- `--volume`: ID of the volume or fully qualified identifier for the volume. To set the…
- `--async`: Return immediately, without waiting for the operation in progress to complete.

### `describe`

Describe a Cloud NetApp Volume Snapshot.

```bash
gcloud netapp volumes snapshots describe SNAPSHOT
gcloud netapp volumes snapshots describe NAME --location=us-central1 --volume=vol1
```

- `--location`: The location of the snapshot. To set the `location` attribute: * provide the…
- `--volume`: ID of the volume or fully qualified identifier for the volume. To set the…

### `list`

List Cloud NetApp Volume Snapshots.

```bash
gcloud netapp volumes snapshots list
gcloud netapp volumes snapshots list --location=us-central1 --volume=vol1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--volume`: ID of the volume or fully qualified identifier for the volume. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a Cloud NetApp Volume Snapshot.

```bash
gcloud netapp volumes snapshots update SNAPSHOT
gcloud netapp volumes snapshots update NAME --location=us-central1 --description="new" --update-labels=key2=val2 --volume=vol1
```

- `--location`: The location of the snapshot. To set the `location` attribute: * provide the…
- `--description`: A description of the Cloud NetApp Snapshot
- `--update-labels`: List of label KEY=VALUE pairs to update. If a label exists, its value is…
- `--volume`: ID of the volume or fully qualified identifier for the volume. To set the…

Flags: `--async` (+2 more: `--help`)
