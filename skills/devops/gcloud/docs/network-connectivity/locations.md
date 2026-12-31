# `gcloud network-connectivity locations`

Get information about supported Network Connectivity Center locations. Back to [index](index.md).

### `describe`

Describe a Network Connectivity Center location.

```bash
gcloud network-connectivity locations describe LOCATION
gcloud network-connectivity locations describe us-central1
```

### `list`

List Network Connectivity Center locations.

```bash
gcloud network-connectivity locations list
gcloud network-connectivity locations list
gcloud network-connectivity locations list --filter="metadata.locationFeatures=SITE_TO_SITE_SPOKES"
```

- `--filter`: Apply a Boolean filter _EXPRESSION_ to each resource item to be listed. If the…

Flags: `--limit`, `--page-size`, `--sort-by`
