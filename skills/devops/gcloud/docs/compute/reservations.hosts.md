# `gcloud compute reservations hosts`

Read Compute Engine reservation hosts. Back to [index](index.md).

### `describe`

Describe a Google Compute Engine host in a reservation.

```bash
gcloud compute reservations hosts describe HOST_NAME
gcloud compute reservations hosts describe my-host --reservation=my-reservation --zone=us-central1-a
```

- `--zone`: The name of the Google Compute Engine zone. To set the `zone` attribute: *…
- `--reservation`: Name of the reservation the host is associated with.

Flags: `--association`, `--reservation-block`, `--reservation-subblock`

### `get-version`

Get software versions for a Compute Engine host in a reservation.

```bash
gcloud compute reservations hosts get-version HOST_NAME
gcloud compute reservations hosts get-version my-host --reservation=my-reservation --zone=us-central1-a
```

- `--zone`: Zone of the host to get version setting for. If not specified and the…
- `--reservation`: Name of the reservation the host is associated with.

Flags: `--async`, `--current`, `--reservation-block`, `--target`

### `list`

List Google Compute Engine hosts for a reservation.

```bash
gcloud compute reservations hosts list
gcloud compute reservations hosts list --reservation=my-reservation --zone=us-central1-a
```

- `--zone`: ID of the zone or fully qualified identifier for the zone. To set the `zone`…
- `--reservation`: Name of the reservation the hosts are associated with.

Flags: `--filter`, `--limit`, `--page-size`, `--reservation-block`, `--reservation-subblock`, `--sort-by`, `--uri`
