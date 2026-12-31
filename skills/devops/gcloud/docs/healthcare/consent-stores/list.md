# `gcloud healthcare consent-stores`

Manage Cloud Healthcare API consent stores. Back to [consent-stores](../consent-stores.md).

### `list`

List Cloud Healthcare API consent stores.

```bash
gcloud healthcare consent-stores list --dataset
gcloud healthcare consent-stores list --filter="labels.key1=value1" --dataset=test-dataset
```

- `--dataset`: ID of the dataset or fully qualified identifier for the dataset. To set the…
- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…
- `--filter`: Apply a Boolean filter _EXPRESSION_ to each resource item to be listed. If the…

Flags: `--limit`, `--page-size`, `--sort-by`, `--uri`
