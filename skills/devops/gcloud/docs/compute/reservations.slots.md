# `gcloud compute reservations slots`

Manage Compute Engine reservation slots. Back to [index](index.md).

### `describe`

Describe a Compute Engine reservation slot.

```bash
gcloud compute reservations slots describe RESERVATION --block-name --slot-name --sub-block-name
gcloud compute reservations slots describe exr1 --zone=my-zone --block-name=my-block         --sub-block-name=my-sub-block --slot-name=my-slot
```

- `--block-name`: The name of the reservation block.
- `--sub-block-name`: The name of the reservation sub block.
- `--slot-name`: The name of the reservation slot.
- `--zone`: Zone of the reservation to describe. If not specified and the `compute/zone`…

### `get-health`

Get the health of a reservation slot.

```bash
gcloud compute reservations slots get-health RESERVATION --block-name --slot-name --sub-block-name
gcloud compute reservations slots get-health exr-1 --zone=ZONE --block-name=block-1           --sub-block-name=sub-block-1 --slot-name=slot-1
```

- `--block-name`: Name of the reservation block.
- `--sub-block-name`: Name of the reservation sub block.
- `--slot-name`: Name of the reservation slot.
- `--zone`: Zone of the reservation to get-health. If not specified and the `compute/zone`…

### `get-version`

Get the version of a reservation slot.

```bash
gcloud compute reservations slots get-version RESERVATION --block-name --slot-name --sub-block-name
gcloud compute reservations slots get-version exr-1 --zone=ZONE --block-name=block-1           --sub-block-name=sub-block-1 --slot-name=slot-1 --current
```

- `--block-name`: The name of the reservation block.
- `--sub-block-name`: The name of the reservation sub block.
- `--slot-name`: The name of the reservation slot.
- `--zone`: Zone of the reservation to get-version. If not specified and the…
- `--current`: Return the applied component versions (`currentComponentVersions`) for the…

Flags: `--target`

### `list`

List Compute Engine reservation slots.

```bash
gcloud compute reservations slots list RESERVATION --block-name --sub-block-name
gcloud compute reservations slots list extended-reservation --block-name=my-block --sub-block-name=my-sub-block --zone=us-central1-a --project=my-project
gcloud compute reservations slots list extended-reservation --block-name=my-block --sub-block-name=my-sub-block --zone=us-central1-a --project=my-project --uri
```

- `--block-name`: The name of the reservation block.
- `--sub-block-name`: The name of the reservation sub block.
- `--zone`: Zone of the reservation to list. If not specified and the `compute/zone`…
- `--uri`: Print a list of resource URIs instead of the default output, and change the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`
