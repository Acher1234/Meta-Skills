# `gcloud network-connectivity operations`

Manage Network Connectivity Center operations. Back to [index](index.md).

### `describe`

Describe a Network Connectivity Center operation.

```bash
gcloud network-connectivity operations describe OPERATION
gcloud network-connectivity operations describe operation-12345 --region=us-central1
```

- `--region`: The location Id. To set the `region` attribute: * provide the argument…

### `list`

List Network Connectivity Center operations.

```bash
gcloud network-connectivity operations list --region
gcloud network-connectivity operations list --region=us-central1
gcloud network-connectivity operations list --region=us-central1 --limit=5
```

- `--region`: ID of the region or fully qualified identifier for the region. To set the…
- `--limit`: Maximum number of resources to list. The default is *unlimited*. This flag…

Flags: `--filter`, `--page-size`, `--sort-by`
