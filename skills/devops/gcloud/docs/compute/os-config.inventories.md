# `gcloud compute os-config inventories`

Display inventory of a Compute Engine VM. Back to [index](index.md).

### `describe`

Describe the inventory data for a Compute Engine VM instance.

```bash
gcloud compute os-config inventories describe INSTANCE
gcloud compute os-config inventories describe my-instance --location=us-central1-a
```

- `--location`: Location of the Compute Engine VM instance. To set the `location` attribute: *…

Flags: `--endpoint-mode`, `--view`

### `list`

List inventory data for all Compute Engine VM instances in a specified location.

```bash
gcloud compute os-config inventories list
gcloud compute os-config inventories list --project=my-project --location=us-central1-a
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--endpoint-mode`, `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`, `--view`
