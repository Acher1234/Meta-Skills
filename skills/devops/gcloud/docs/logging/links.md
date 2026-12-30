# `gcloud logging links`

Manage linked datasets. Back to [index](index.md).

### `create`  ⚠️ write

Create a linked dataset on an analytics log bucket.

```bash
gcloud logging links create LINK_ID --bucket --location
gcloud logging links create my-link --bucket=my-bucket --location=global
```

- `--location`: Location of the bucket that will hold the linked datasert.
- `--bucket`: ID of the bucket that will hold the linked dataset

Flags: `--async`, `--billing-account`, `--description`, `--folder`, `--organization`, `--project`

### `delete`  ⚠️ write

Delete a linked dataset.

```bash
gcloud logging links delete LINK_ID --bucket --location
gcloud logging links delete my-link --bucket=my-bucket --location=global
```

- `--location`: Location of the bucket.
- `--bucket`: ID of bucket

Flags: `--async`, `--billing-account`, `--folder`, `--organization`, `--project`

### `describe`

Display information about a linked dataset.

```bash
gcloud logging links describe LINK_ID --bucket --location
gcloud logging links describe my-link --bucket=my-bucket --location=global
```

- `--location`: Location of the bucket.
- `--bucket`: ID of bucket

Flags: `--billing-account`, `--folder`, `--organization`, `--project`

### `list`

List created linked datasets on the specified bucket.

```bash
gcloud logging links list --bucket --location
gcloud logging links list
```

- `--location`: Location of the specified bucket
- `--bucket`: ID of bucket

Flags: `--billing-account`, `--filter`, `--folder`, `--limit`, `--organization`, `--page-size`, `--project`, `--sort-by`, `--uri`
