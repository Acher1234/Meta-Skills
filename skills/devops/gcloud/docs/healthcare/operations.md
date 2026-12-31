# `gcloud healthcare operations`

Manage Cloud Healthcare API operations. Back to [index](index.md).

### `describe`

Describe a Cloud Healthcare API operation.

```bash
gcloud healthcare operations describe OPERATION
gcloud healthcare operations describe 1234567890 --dataset=test-dataset
```

- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…
- `--dataset`: Cloud Healthcare dataset. To set the `dataset` attribute: * provide the…

### `list`

List Cloud Healthcare API operations.

```bash
gcloud healthcare operations list --dataset
gcloud healthcare operations list --dataset=test-dataset
```

- `--dataset`: ID of the dataset or fully qualified identifier for the dataset. To set the…
- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
