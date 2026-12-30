# `gcloud logging buckets`

Manage Cloud Logging buckets. Back to [index](index.md).

### `create`  ⚠️ write

Create a bucket.

```bash
gcloud logging buckets create BUCKET_ID --location
```

- `--location`: Location in which to create the bucket. Once the bucket is created, the…

Flags: `--async`, `--cmek-kms-key-name`, `--description`, `--enable-analytics`, `--index`, `--restricted-fields`, `--retention-days`

### `delete`  ⚠️ write

Delete a bucket.

```bash
gcloud logging buckets delete BUCKET_ID --location
```

- `--location`: Location of the bucket.

Flags: `--billing-account`, `--folder`, `--organization`, `--project`

### `describe`

Display information about a bucket.

```bash
gcloud logging buckets describe BUCKET_ID --location
gcloud logging buckets describe my-bucket --location=global
```

- `--location`: Location of the bucket.

Flags: `--billing-account`, `--folder`, `--organization`, `--project`

### `list`

List the defined buckets.

```bash
gcloud logging buckets list
gcloud logging buckets list
```

- `--location`: Location from which to list buckets. By default, buckets in all locations will…

Flags: `--billing-account`, `--filter`, `--folder`, `--limit`, `--organization`, `--page-size`, `--project`, `--sort-by`, `--uri`

### `undelete`  ⚠️ write

Undelete a bucket.

```bash
gcloud logging buckets undelete BUCKET_ID --location
```

- `--location`: Location of the bucket.

Flags: `--billing-account`, `--folder`, `--organization`, `--project`

### `update`  ⚠️ write

Update a bucket.

```bash
gcloud logging buckets update BUCKET_ID --location
gcloud logging buckets update my-bucket --location=global --description=my-new-description
gcloud logging buckets update my-bucket --location=global --clear-indexes
```

- `--location`: Location of the bucket.
- `--description`: A new description for the bucket.
- `--clear-indexes`: Remove all logging indexes from the bucket.

Flags: `--async`, `--billing-account`, `--cmek-kms-key-name`, `--enable-analytics`, `--folder`, `--locked`, `--organization`, `--project`, `--restricted-fields`, `--retention-days` (+3 more: `--help`)
