# `gcloud oracle-database databases`

Manage Database resources. Back to [index](index.md).

### `describe`

Get details of a Database.

```bash
gcloud oracle-database databases describe DATABASE
gcloud oracle-database databases describe my-database --location=us-east4
```

- `--location`: The location id of the database resource. To set the `location` attribute: *…

### `list`

List databases.

```bash
gcloud oracle-database databases list --location
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
