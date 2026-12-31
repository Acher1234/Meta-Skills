# `gcloud compute tpus tpu-vm accelerator-types`

List or Describe Available Cloud TPU VM node accelerator types. Back to [index](index.md).

### `describe`

Describe an accelerator type available for Cloud TPU VM nodes.

```bash
gcloud compute tpus tpu-vm accelerator-types describe ACCELERATOR_TYPE
gcloud compute tpus tpu-vm accelerator-types describe v3-8 --zone=us-central1-b
```

- `--zone`: Zone of the Cloud TPU. If not specified, will use `default` compute/zone. To…

### `list`

List available accelerator types for Cloud TPU VM nodes.

```bash
gcloud compute tpus tpu-vm accelerator-types list
gcloud compute tpus tpu-vm accelerator-types list --zone=us-central1-b
```

- `--zone`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`
