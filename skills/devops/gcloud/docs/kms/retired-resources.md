# `gcloud kms retired-resources`

Manage retired resources. Back to [index](index.md).

### `describe`

Get metadata for a given retired resource.

```bash
gcloud kms retired-resources describe RETIRED_RESOURCE
```

- `--location`: The Google Cloud location for the retired-resource. To set the `location`…

### `list`

List the retired resources within a location.

```bash
gcloud kms retired-resources list --location
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
