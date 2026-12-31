# `gcloud bigtable materialized-views`

Manage Bigtable materialized views. Back to [index](index.md).

### `create`  ⚠️ write

Create a new Bigtable materialized view.

```bash
gcloud bigtable materialized-views create MATERIALIZED_VIEW --query
gcloud bigtable materialized-views create my-materialized-view-id --instance=my-instance-id --query="SELECT my-column-family FROM my-table" --deletion-protection=false
```

- `--query`: The query of the view.
- `--instance`: Bigtable instance for the materialized view. To set the `instance` attribute:…
- `--deletion-protection`: Whether the view is protected from deletion.

Flags: `--async`, `--ignore-warnings`

### `delete`  ⚠️ write

Delete a Bigtable materialized view.

```bash
gcloud bigtable materialized-views delete MATERIALIZED_VIEW
gcloud bigtable materialized-views delete my-materialized-view-id --instance=my-instance-id
```

- `--instance`: Bigtable instance for the materialized view. To set the `instance` attribute:…

### `describe`

Describe an existing Bigtable materialized view.

```bash
gcloud bigtable materialized-views describe MATERIALIZED_VIEW
gcloud bigtable materialized-views describe my-materialized-view-id --instance=my-instance-id --view=schema
gcloud bigtable materialized-views describe my-materialized-view-id --instance=my-instance-id
```

- `--instance`: Bigtable instance for the materialized view. To set the `instance` attribute:…
- `--view`: Specifies what type of information to return about the view. _VIEW_ must be…

### `list`

List existing Bigtable materialized views.

```bash
gcloud bigtable materialized-views list --instance
gcloud bigtable materialized-views list --instance=my-instance-id
gcloud bigtable materialized-views list --instance=my-instance-id --view=schema
```

- `--instance`: ID of the instance or fully qualified identifier for the instance. To set the…
- `--view`: Specifies what type of information to return about the view. _VIEW_ must be…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a Bigtable materialized view.

```bash
gcloud bigtable materialized-views update MATERIALIZED_VIEW --deletion-protection
gcloud bigtable materialized-views update my-materialized-view-id --instance=my-instance-id --deletion-protection=true
```

- `--deletion-protection`: Whether the view is protected from deletion.
- `--instance`: Bigtable instance for the materialized view. To set the `instance` attribute:…

Flags: `--async`
