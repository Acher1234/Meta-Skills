# `gcloud compute future-reservations`

Manage Compute Engine future reservations. Back to [index](index.md).

### `cancel`  ⚠️ write

Cancel a Compute Engine future reservation.

```bash
gcloud compute future-reservations cancel FUTURE_RESERVATION
gcloud compute future-reservations cancel my-reservation --zone=ZONE
```

- `--zone`: The name of the Google Compute Engine zone. To set the `zone` attribute: *…

Flags: `--async`

### `create`  ⚠️ write

Create a Compute Engine reservation.

```bash
gcloud compute future-reservations create FUTURE_RESERVATION (--source-instance-template) --auto-delete-auto-created-reservations (--duration \| --end-time) --start-time
```

- `--auto-delete-auto-created-reservations`: If specified, the auto-created reservations for a future reservation are…
- `--duration`: Alternate way of specifying time in the number of seconds to terminate…
- `--end-time`: End time of the Future Reservation. The end time must be an RFC3339 valid…
- `--source-instance-template`: The url of the instance template that will be used to populate the fields of…
- `--start-time`: Start time of the Future Reservation. The start time must be an RFC3339 valid…

Flags: `--accelerator`, `--auto-created-reservations-delete-time`, `--auto-created-reservations-duration`, `--chip-count`, `--commitment-name`, `--commitment-plan`, `--deployment-type`, `--description`, `--local-ssd`, `--machine-type`, `--min-cpu-platform`, `--name-prefix`, `--planning-status`, `--previous-commitment-terms`, `--require-specific-reservation`, `--reservation-mode`, `--reservation-name`, `--resource-manager-tags`, `--scheduling-type`, `--share-setting` (+5 more: `--help`)

### `delete`  ⚠️ write

Delete a Compute Engine future reservation.

```bash
gcloud compute future-reservations delete FUTURE_RESERVATION
gcloud compute future-reservations delete my-reservation --zone=ZONE
```

- `--zone`: The name of the Google Compute Engine zone. To set the `zone` attribute: *…

Flags: `--async`

### `describe`

Show details about a Compute Engine future reservation.

```bash
gcloud compute future-reservations describe FUTURE_RESERVATION
gcloud compute future-reservations describe my-reservation --zone=ZONE
```

- `--zone`: The name of the Google Compute Engine zone. To set the `zone` attribute: *…

### `list`

List Compute Engine future reservations.

```bash
gcloud compute future-reservations list
gcloud compute future-reservations list my-future-reservation
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update Compute Engine future reservations.

```bash
gcloud compute future-reservations update FUTURE_RESERVATION
gcloud compute future-reservations update my-future-reservation --total-count=1000 --start-time=2021-11-10T07:00:00Z
```

- `--zone`: Zone of the future reservation to update. If not specified and the…
- `--total-count`: The total number of instances for which capacity assurance is requested at a…
- `--start-time`: Start time of the Future Reservation. The start time must be an RFC3339 valid…

Flags: `--accelerator`, `--auto-created-reservations-delete-time`, `--auto-created-reservations-duration`, `--auto-delete-auto-created-reservations`, `--commitment-name`, `--commitment-plan`, `--deployment-type`, `--description`, `--duration`, `--enable-emergent-maintenance`, `--end-time`, `--local-ssd`, `--machine-type`, `--min-cpu-platform`, `--name-prefix`, `--planning-status`, `--previous-commitment-terms`, `--require-specific-reservation`, `--reservation-name`, `--scheduling-type` (+6 more: `--help`)
