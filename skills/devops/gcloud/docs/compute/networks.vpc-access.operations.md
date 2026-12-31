# `gcloud compute networks vpc-access operations`

Manage operations resource for VPC Access Service. Back to [index](index.md).

### `describe`

Show metadata for a VPC Access Service operation.

```bash
gcloud compute networks vpc-access operations describe OPERATION
gcloud compute networks vpc-access operations describe operation-1564112342235-435a134f8c3f8-81bb4b49-0830c1f8 --region=us-central
```

- `--region`: Compute region (e.g. us-central1) for the connector. To set the `region`…

### `list`

List VPC Access Service operations.

```bash
gcloud compute networks vpc-access operations list --region
gcloud compute networks vpc-access operations list --region=us-central1 --limit=5
```

- `--region`: ID of the region or fully qualified identifier for the region. To set the…
- `--limit`: Maximum number of resources to list. The default is *unlimited*. This flag…

Flags: `--filter`, `--page-size`, `--sort-by`, `--uri`
