# `gcloud oracle-database pluggable-databases`

Manage Pluggable Database resources. Back to [index](index.md).

### `describe`

Get details of a PluggableDatabase.

```bash
gcloud oracle-database pluggable-databases describe PLUGGABLE_DATABASE
gcloud oracle-database pluggable-databases describe my-pluggable-database --location=us-east4
```

- `--location`: The location id of the pluggableDatabase resource. To set the `location`…

### `list`

List pluggable databases.

```bash
gcloud oracle-database pluggable-databases list --location
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
