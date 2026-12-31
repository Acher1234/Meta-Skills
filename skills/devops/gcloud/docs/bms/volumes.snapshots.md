# `gcloud bms volumes snapshots`

Manage snapshots for Bare Metal Solution volumes. Back to [index](index.md).

### `delete`  ⚠️ write

Delete a Bare Metal Solution boot volume snapshot.

```bash
gcloud bms volumes snapshots delete SNAPSHOT
gcloud bms volumes snapshots delete my-snapshot --region=us-central1 --volume=my-boot-volume
```

- `--region`: Region of the resource. To set the `region` attribute: * provide the argument…
- `--volume`: Bare Metal Solution volume. To set the `volume` attribute: * provide the…

### `describe`

Describe a Bare Metal Solution boot volume snapshot.

```bash
gcloud bms volumes snapshots describe SNAPSHOT
gcloud bms volumes snapshots describe my-snapshot --region=us-central1 --volume=my-boot-volume
```

- `--region`: Region of the resource. To set the `region` attribute: * provide the argument…
- `--volume`: Bare Metal Solution volume. To set the `volume` attribute: * provide the…

### `list`

List snapshots for a Bare Metal Solution boot volume.

```bash
gcloud bms volumes snapshots list --volume
gcloud bms volumes snapshots list --region=us-central1 --volume=my-boot-volume
```

- `--volume`: ID of the volume or fully qualified identifier for the volume. To set the…
- `--region`: Region of the resource. To set the `region` attribute: * provide the argument…

Flags: `--filter`, `--limit`
