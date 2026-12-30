# `gcloud edge-cloud container machines`

Manage Kubernetes Edge machines. Back to [index](index.md).

### `describe`

Show details about the machine.

```bash
gcloud edge-cloud container machines describe MACHINE
gcloud edge-cloud container machines describe my-machine --location=us-central1
```

- `--location`: The global location name. To set the `location` attribute: * provide the…

### `list`

List Edge Container machines.

```bash
gcloud edge-cloud container machines list
gcloud edge-cloud container machines list --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
