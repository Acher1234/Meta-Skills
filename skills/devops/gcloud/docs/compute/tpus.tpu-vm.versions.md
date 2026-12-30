# `gcloud compute tpus tpu-vm versions`

Explore available runtime versions for Cloud TPU VM nodes. Back to [index](index.md).

### `describe`

Describe a runtime version available for Cloud TPU VM nodes.

```bash
gcloud compute tpus tpu-vm versions describe VERSION
gcloud compute tpus tpu-vm versions describe 1.15 --zone=us-central1-b
```

- `--zone`: Zone of the Cloud TPU. If not specified, will use `default` compute/zone. To…

### `list`

List available runtime versions for Cloud TPU VM nodes.

```bash
gcloud compute tpus tpu-vm versions list
gcloud compute tpus tpu-vm versions list --zone=us-central1-b
```

- `--zone`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`
