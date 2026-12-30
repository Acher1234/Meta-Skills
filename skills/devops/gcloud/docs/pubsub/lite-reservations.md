# `gcloud pubsub lite-reservations`

Manage Pub/Sub Lite reservations. Back to [index](index.md).

### `create`  ⚠️ write

Create a Pub/Sub Lite reservation.

```bash
gcloud pubsub lite-reservations create RESERVATION --location --throughput-capacity
gcloud pubsub lite-reservations create myreservation --location=us-central1 --throughput-capacity=2
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--throughput-capacity`: Reservation throughput capacity. Every unit of throughput capacity is…

### `delete`  ⚠️ write

Delete a Pub/Sub Lite reservation.

```bash
gcloud pubsub lite-reservations delete RESERVATION
gcloud pubsub lite-reservations delete myreservation --location=us-central1
```

- `--location`: ID of the location of the Pub/Sub Lite resource. To set the `location`…

### `describe`

Describe a Pub/Sub Lite reservation.

```bash
gcloud pubsub lite-reservations describe RESERVATION
gcloud pubsub lite-reservations describe myreservation --location=us-central1
```

- `--location`: ID of the location of the Pub/Sub Lite resource. To set the `location`…

### `list`

List Pub/Sub Lite reservations.

```bash
gcloud pubsub lite-reservations list --location
gcloud pubsub lite-reservations list --location=us-central1 --limit=5
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--limit`: Maximum number of resources to list. The default is *unlimited*. This flag…

Flags: `--filter`, `--page-size`, `--sort-by`

### `list-topics`

List Pub/Sub Lite topics for a given Lite reservation.

```bash
gcloud pubsub lite-reservations list-topics RESERVATION
gcloud pubsub lite-reservations list-topics myreservation --location=us-central1
```

- `--location`: ID of the location of the Pub/Sub Lite resource. To set the `location`…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `update`  ⚠️ write

Update a Pub/Sub Lite reservation.

```bash
gcloud pubsub lite-reservations update RESERVATION
gcloud pubsub lite-reservations update myreservation --location=us-central1 --throughput-capacity=2
```

- `--location`: ID of the location of the Pub/Sub Lite resource. To set the `location`…
- `--throughput-capacity`: Reservation throughput capacity. Every unit of throughput capacity is…
