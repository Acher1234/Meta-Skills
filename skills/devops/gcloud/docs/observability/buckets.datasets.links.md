# `gcloud observability buckets datasets links`

Commands to create, read, update, and delete Links within Datasets. Back to [index](index.md).

### `create`  ⚠️ write

Create links.

```bash
gcloud observability buckets datasets links create LINK
gcloud observability buckets datasets links create
```

- `--location`: The location id of the link resource. To set the `location` attribute: *…

Flags: `--async`, `--bucket`, `--dataset`, `--description`, `--display-name`

### `delete`  ⚠️ write

Delete links.

```bash
gcloud observability buckets datasets links delete LINK
gcloud observability buckets datasets links delete
```

- `--location`: The location id of the link resource. To set the `location` attribute: *…

Flags: `--async`, `--bucket`, `--dataset`

### `describe`

Describe links.

```bash
gcloud observability buckets datasets links describe LINK
gcloud observability buckets datasets links describe
```

- `--location`: The location id of the link resource. To set the `location` attribute: *…

Flags: `--bucket`, `--dataset`

### `list`

List links.

```bash
gcloud observability buckets datasets links list --dataset
gcloud observability buckets datasets links list
```

- `--dataset`: ID of the dataset or fully qualified identifier for the dataset. To set the…
- `--location`: The location id of the dataset resource. To set the `location` attribute: *…

Flags: `--bucket`, `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update links.

```bash
gcloud observability buckets datasets links update LINK
gcloud observability buckets datasets links update
```

- `--location`: The location id of the link resource. To set the `location` attribute: *…

Flags: `--async`, `--bucket`, `--dataset`, `--description`, `--display-name`
