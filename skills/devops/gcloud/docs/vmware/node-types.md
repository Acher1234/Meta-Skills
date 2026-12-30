# `gcloud vmware node-types`

Show node types in Google Cloud VMware Engine. Back to [index](index.md).

### `describe`

Display data associated with a Google Cloud VMware Engine node type.

```bash
gcloud vmware node-types describe NODE_TYPE
gcloud vmware node-types describe standard-72 --location=us-central1 --project=my-project
gcloud vmware node-types describe standard-72
```

- `--location`: Location of the private cloud or cluster. To set the `location` attribute: *…

### `list`

List supported Google Cloud VMware Engine node types.

```bash
gcloud vmware node-types list
gcloud vmware node-types list --location=us-central1 --project=my-project
gcloud vmware node-types list
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
