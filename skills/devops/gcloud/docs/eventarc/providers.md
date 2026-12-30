# `gcloud eventarc providers`

Explore event providers available in Eventarc. Back to [index](index.md).

### `describe`

Describe an Eventarc event provider.

```bash
gcloud eventarc providers describe PROVIDER
gcloud eventarc providers describe my-provider
```

- `--location`: The location for the Eventarc provider, which should be either `global` or one…

### `list`

List event providers available in Eventarc.

```bash
gcloud eventarc providers list
gcloud eventarc providers list --location=us-central1
gcloud eventarc providers list --location=-
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--name`, `--page-size`, `--sort-by`, `--uri`
