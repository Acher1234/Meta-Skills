# `gcloud vmware private-connections routes`

Manage private connection peering routes in Google Cloud VMware Engine. Back to [index](index.md).

### `list`

List Google Cloud private connection peering routes.

```bash
gcloud vmware private-connections routes list --private-connection
gcloud vmware private-connections routes list --private-connection=my-private-connection --location=us-west1 --project=my-project
gcloud vmware private-connections routes list --private-connection=my-private-connection
```

- `--private-connection`: ID of the Private Connection or fully qualified identifier for the Private…
- `--location`: The resource name of the location. To set the `location` attribute: * provide…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
