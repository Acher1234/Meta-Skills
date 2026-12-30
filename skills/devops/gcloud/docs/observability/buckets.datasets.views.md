# `gcloud observability buckets datasets views`

Commands to read Views within Datasets. Back to [index](index.md).

### `describe`

Describe views.

```bash
gcloud observability buckets datasets views describe VIEW
gcloud observability buckets datasets views describe
```

- `--location`: The location id of the view resource. To set the `location` attribute: *…

Flags: `--bucket`, `--dataset`

### `list`

List views.

```bash
gcloud observability buckets datasets views list --dataset
gcloud observability buckets datasets views list
```

- `--dataset`: ID of the dataset or fully qualified identifier for the dataset. To set the…
- `--location`: The location id of the dataset resource. To set the `location` attribute: *…

Flags: `--bucket`, `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
