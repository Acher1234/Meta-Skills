# `gcloud bigtable logical-views`

Manage Bigtable logical views. Back to [index](index.md).

### `create`  ⚠️ write

Create a new Bigtable logical view.

```bash
gcloud bigtable logical-views create LOGICAL_VIEW --query
gcloud bigtable logical-views create my-logical-view-id --instance=my-instance-id --query="SELECT my-column-family FROM my-table"
```

- `--query`: The query of the view.
- `--instance`: Bigtable instance for the logical view. To set the `instance` attribute: *…

Flags: `--async`, `--deletion-protection`

### `delete`  ⚠️ write

Delete a Bigtable logical view.

```bash
gcloud bigtable logical-views delete LOGICAL_VIEW
gcloud bigtable logical-views delete my-logical-view-id --instance=my-instance-id
```

- `--instance`: Bigtable instance for the logical view. To set the `instance` attribute: *…

### `describe`

Describe an existing Bigtable logical view.

```bash
gcloud bigtable logical-views describe LOGICAL_VIEW
gcloud bigtable logical-views describe my-logical-view-id --instance=my-instance-id
```

- `--instance`: Bigtable instance for the logical view. To set the `instance` attribute: *…

### `list`

List existing Bigtable logical views.

```bash
gcloud bigtable logical-views list --instance
gcloud bigtable logical-views list --instance=my-instance-id
```

- `--instance`: ID of the instance or fully qualified identifier for the instance. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a Bigtable logical view.

```bash
gcloud bigtable logical-views update LOGICAL_VIEW
gcloud bigtable logical-views update my-logical-view-id --instance=my-instance-id --query="SELECT my-column-family2 FROM my-table"
gcloud bigtable logical-views update my-logical-view-id --instance=my-instance-id --deletion-protection
```

- `--instance`: Bigtable instance for the logical view. To set the `instance` attribute: *…
- `--query`: The query of the view.
- `--deletion-protection`: Whether the view is protected from deletion.

Flags: `--async`
