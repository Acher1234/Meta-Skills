# `gcloud compute tpus versions`

Explore Available Tensorflow versions for Cloud TPUs. Back to [index](index.md).

### `describe`

Describe a Tensorflow version available for Cloud TPUs.

```bash
gcloud compute tpus versions describe VERSION
gcloud compute tpus versions describe 1.15 --zone=us-central1-b
```

- `--zone`: The compute/zone of the Cloud TPU. If not specified, will use `default`…

### `list`

List available Tensorflow versions.

```bash
gcloud compute tpus versions list
gcloud compute tpus versions list --zone=us-central1-b
```

- `--zone`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`
