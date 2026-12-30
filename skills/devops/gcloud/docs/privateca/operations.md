# `gcloud privateca operations`

Manage operations. Back to [index](index.md).

### `describe`

Describe an operation ran on the Private CA API.

```bash
gcloud privateca operations describe OPERATION
gcloud privateca operations describe operation-12345 --location=us-west1
```

- `--location`: The location of the operation to describe. To set the `location` attribute: *…

### `list`

List operations for the Private CA API.

```bash
gcloud privateca operations list
gcloud privateca operations list
gcloud privateca operations list --location=us-west1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
