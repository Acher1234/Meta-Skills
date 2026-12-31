# `gcloud edge-cloud networking interconnects`

Manage Distributed Cloud Edge Network interconnects. Back to [index](index.md).

### `describe`

Show details about the Distributed Cloud Edge Network interconnect.

```bash
gcloud edge-cloud networking interconnects describe INTERCONNECT
gcloud edge-cloud networking interconnects describe my-interconnect1 --location=us-central1 --zone=us-central1-edge-den1
```

- `--location`: The global location name. To set the `location` attribute: * provide the…
- `--zone`: The name of the Google Distributed Cloud Edge zone. To set the `zone`…

### `get-diagnostics`

Get the diagnostics of a specified Distributed Cloud Edge Network interconnect.

```bash
gcloud edge-cloud networking interconnects get-diagnostics INTERCONNECT
gcloud edge-cloud networking interconnects get-diagnostics my-interconnect --location=us-central1 --zone=us-central1-edge-den1
```

- `--location`: The Cloud location for the interconnect. To set the `location` attribute: *…
- `--zone`: The zone of the interconnect. To set the `zone` attribute: * provide the…

### `list`

List Distributed Cloud Edge Network interconnects.

```bash
gcloud edge-cloud networking interconnects list --zone
gcloud edge-cloud networking interconnects list --location=us-central1 --zone=us-central1-edge-den1
```

- `--zone`: ID of the zone or fully qualified identifier for the zone. To set the `zone`…
- `--location`: The global location name. To set the `location` attribute: * provide the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
