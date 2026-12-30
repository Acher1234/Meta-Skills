# `gcloud vmware private-clouds clusters nodes`

Manage nodes in Google Cloud VMware Engine. Back to [index](index.md).

### `describe`

Describe a Google Cloud VMware Engine node.

```bash
gcloud vmware private-clouds clusters nodes describe NODE
gcloud vmware private-clouds clusters nodes describe my-node --location=us-west2-a --project=my-project --private-cloud=my-private-cloud --cluster=my-cluster
gcloud vmware private-clouds clusters nodes describe my-node --private-cloud=my-private-cloud --cluster=my-cluster
```

- `--location`: Location of the private cloud or cluster. To set the `location` attribute: *…
- `--private-cloud`: VMware Engine private cloud. To set the `private-cloud` attribute: * provide…
- `--cluster`: Resource ID of the cluster To set the `cluster` attribute: * provide the…

### `list`

List nodes in a Google Cloud VMware Engine private cloud's cluster.

```bash
gcloud vmware private-clouds clusters nodes list --cluster
gcloud vmware private-clouds clusters nodes list --location=us-west2-a --project=my-project --private-cloud=my-private-cloud --cluster=my-cluster
gcloud vmware private-clouds clusters nodes list --private-cloud=my-private-cloud --cluster=my-cluster
```

- `--cluster`: ID of the cluster or fully qualified identifier for the cluster. To set the…
- `--location`: Location of the private cloud or cluster. To set the `location` attribute: *…
- `--private-cloud`: VMware Engine private cloud. To set the `private-cloud` attribute: * provide…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
