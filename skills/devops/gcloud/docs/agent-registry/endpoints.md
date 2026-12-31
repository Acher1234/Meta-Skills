# `gcloud agent-registry endpoints`

Manage Endpoint resources. Back to [index](index.md).

### `describe`

Retrieve endpoint details.

```bash
gcloud agent-registry endpoints describe ENDPOINT
gcloud agent-registry endpoints describe my-endpoint --location=us-central1
```

- `--location`: The location id of the endpoint resource. To set the `location` attribute: *…

### `list`

Enumerate service endpoints.

```bash
gcloud agent-registry endpoints list --location
gcloud agent-registry endpoints list --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
