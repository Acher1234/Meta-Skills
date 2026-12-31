# `gcloud compute hosts`

Read Compute Engine hosts. Back to [index](index.md).

### `describe`

Describe a Google Compute Engine host.

```bash
gcloud compute hosts describe HOST_NAME
gcloud compute hosts describe my-host --zone=us-central1-a
```

- `--zone`: The name of the Google Compute Engine zone. To set the `zone` attribute: *…

Flags: `--association`, `--reservation`, `--reservation-block`, `--reservation-subblock`

### `get-version`

Get software versions for a Compute Engine host.

```bash
gcloud compute hosts get-version HOST_NAME
gcloud compute hosts get-version my-host --zone=us-central1-a
```

- `--zone`: Zone of the host to get version setting for. If not specified and the…

Flags: `--async`, `--current`, `--reservation`, `--reservation-block`, `--target`

### `list`

List Google Compute Engine hosts.

```bash
gcloud compute hosts list
gcloud compute hosts list --zone=us-central1-a
```

- `--zone`: ID of the zone or fully qualified identifier for the zone. To set the `zone`…

Flags: `--filter`, `--limit`, `--page-size`, `--reservation`, `--reservation-block`, `--reservation-subblock`, `--sort-by`, `--uri`
