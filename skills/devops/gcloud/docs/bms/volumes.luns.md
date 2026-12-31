# `gcloud bms volumes luns`

Manage bare metal logical unit numbers (LUNs) in Bare Metal Solution. Back to [index](index.md).

### `describe`

Describe a Bare Metal Solution LUN.

```bash
gcloud bms volumes luns describe LUN
gcloud bms volumes luns describe my-lun --region=us-central1 --volume=my-volume
```

- `--region`: Region of the resource. To set the `region` attribute: * provide the argument…
- `--volume`: Bare Metal Solution volume. To set the `volume` attribute: * provide the…

### `list`

List Bare Metal Solution LUNs in a project.

```bash
gcloud bms volumes luns list --volume
gcloud bms volumes luns list --region=us-central1 --volume=my-volume
```

- `--volume`: ID of the volume or fully qualified identifier for the volume. To set the…
- `--region`: Region of the resource. To set the `region` attribute: * provide the argument…

Flags: `--filter`, `--limit`
