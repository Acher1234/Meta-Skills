# `gcloud observability buckets datasets`

Commands to create, read, update, and delete Datasets within Observability Buckets. Back to [index](index.md).

### `describe`

Describe datasets.

```bash
gcloud observability buckets datasets describe DATASET
gcloud observability buckets datasets describe
```

- `--location`: The location id of the dataset resource. To set the `location` attribute: *…

Flags: `--bucket`

### `list`

List datasets.

```bash
gcloud observability buckets datasets list --bucket
gcloud observability buckets datasets list
```

- `--bucket`: ID of the bucket or fully qualified identifier for the bucket. To set the…
- `--location`: The location id of the bucket resource. To set the `location` attribute: *…

Flags: `--filter`, `--limit`, `--page-size`, `--show-deleted`, `--sort-by`, `--uri`
