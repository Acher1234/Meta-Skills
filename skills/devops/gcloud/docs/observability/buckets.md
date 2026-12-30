# `gcloud observability buckets`

Commands to create, read, update, and delete Observability Buckets. Back to [index](index.md).

### `create`  ⚠️ write

Create a bucket.

```bash
gcloud observability buckets create BUCKET
gcloud observability buckets create my-bucket --location=us-central1
```

- `--location`: The location id of the bucket resource. To set the `location` attribute: *…

Flags: `--async`, `--cmek-settings-kms-key`, `--description`, `--display-name`

### `describe`

Describe buckets.

```bash
gcloud observability buckets describe BUCKET
gcloud observability buckets describe
```

- `--location`: The location id of the bucket resource. To set the `location` attribute: *…

### `list`

List buckets.

```bash
gcloud observability buckets list --location
gcloud observability buckets list
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--show-deleted`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a bucket.

```bash
gcloud observability buckets update BUCKET
gcloud observability buckets update my-bucket --location=us-central1 --display-name="My Bucket"
```

- `--location`: The location id of the bucket resource. To set the `location` attribute: *…
- `--display-name`: User friendly display name.

Flags: `--async`, `--cmek-settings-kms-key`, `--description` (+1 more: `--help`)
