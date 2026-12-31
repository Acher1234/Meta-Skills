# `gcloud compute tpus accelerator-types`

List or Describe Available Cloud TPU accelerator types. Back to [index](index.md).

### `describe`

Describe an accelerator type available for Cloud TPUs.

```bash
gcloud compute tpus accelerator-types describe ACCELERATOR_TYPE
gcloud compute tpus accelerator-types describe v3-8 --zone=us-central1-b
```

- `--zone`: The compute/zone of the Cloud TPU. If not specified, will use `default`…

### `list`

List available accelerator types for Cloud TPUs.

```bash
gcloud compute tpus accelerator-types list
gcloud compute tpus accelerator-types list --zone=us-central1-b
```

- `--zone`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`
