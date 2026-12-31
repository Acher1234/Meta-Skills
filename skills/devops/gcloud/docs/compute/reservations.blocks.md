# `gcloud compute reservations blocks`

Manage Compute Engine reservation blocks. Back to [index](index.md).

### `describe`

Describe a Compute Engine reservation block.

```bash
gcloud compute reservations blocks describe RESERVATION --block-name
gcloud compute reservations blocks describe my-reservation --zone=my-zone --block-name=my-reservation-block-0001
```

- `--block-name`: The name of the reservation block.
- `--zone`: Zone of the reservation to describe. If not specified and the `compute/zone`…

Flags: `--full-view`

### `list`

List Compute Engine reservation blocks.

```bash
gcloud compute reservations blocks list RESERVATION
gcloud compute reservations blocks list my-reservation --zone=us-central1-a --project=my-project
gcloud compute reservations blocks list my-reservation --zone=us-central1-a --project=my-project --uri
```

- `--zone`: Zone of the reservation to operate on. If not specified and the `compute/zone`…
- `--uri`: Print a list of resource URIs instead of the default output, and change the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `perform-maintenance`  ⚠️ write

Perform maintenance on a reservation block within a reservation.

```bash
gcloud compute reservations blocks perform-maintenance RESERVATION --block-name
gcloud compute reservations blocks perform-maintenance my-reservation --zone=my-zone --block-name=my-reservation-block-0001 --scope=all
```

- `--block-name`: The name of the reservation block.
- `--zone`: Zone of the reservation to perform-maintenance. If not specified and the…
- `--scope`: The maintenance scope to set for the reservation block. _SCOPE_ must be one…

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a Compute Engine reservation block.

```bash
gcloud compute reservations blocks set-iam-policy RESERVATION_BLOCK POLICY_FILE
gcloud compute reservations blocks set-iam-policy my-reservation-block --reservation=my-reservation --zone=ZONE policy.json
```

- `--zone`: The name of the Google Compute Engine zone. To set the `zone` attribute: *…
- `--reservation`: The name of the Google Compute Engine reservation. To set the `reservation`…
