# `gcloud edge-cloud networking interconnects attachments`

Manage Distributed Cloud Edge Network interconnect attachments. Back to [index](index.md).

### `delete`  ⚠️ write

Delete a Distributed Cloud Edge Network interconnect attachment.

```bash
gcloud edge-cloud networking interconnects attachments delete INTERCONNECT_ATTACHMENT
gcloud edge-cloud networking interconnects attachments delete my-attachment --location=us-central1 --zone=us-central1-edge-den1
```

- `--location`: The global location name. To set the `location` attribute: * provide the…
- `--zone`: The name of the Google Distributed Cloud Edge zone. To set the `zone`…

Flags: `--async`

### `describe`

Show details about a Distributed Cloud Edge Network interconnect attachment.

```bash
gcloud edge-cloud networking interconnects attachments describe INTERCONNECT_ATTACHMENT
gcloud edge-cloud networking interconnects attachments describe my-attachment --location=us-central1 --zone=us-central1-edge-den1
```

- `--location`: The global location name. To set the `location` attribute: * provide the…
- `--zone`: The name of the Google Distributed Cloud Edge zone. To set the `zone`…

### `list`

List Distributed Cloud Edge Network interconnect attachments.

```bash
gcloud edge-cloud networking interconnects attachments list --zone
gcloud edge-cloud networking interconnects attachments list --location=us-central1 --zone=us-central1-edge-den1
```

- `--zone`: ID of the zone or fully qualified identifier for the zone. To set the `zone`…
- `--location`: The global location name. To set the `location` attribute: * provide the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
