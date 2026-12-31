# `gcloud vmware network-peerings routes`

Manage VMware Engine VPC peering routes using Google Cloud VMware Engine. Back to [index](index.md).

### `list`

List Google Cloud VMware Engine VPC network peering routes.

```bash
gcloud vmware network-peerings routes list --network-peering
gcloud vmware network-peerings routes list --network-peering=my-peering --filter="direction=INCOMING"
gcloud vmware network-peerings routes list --network-peering=my-peering --filter="direction=OUTGOING"
```

- `--network-peering`: ID of the VMware Engine VPC network peering or fully qualified identifier for…
- `--location`: The resource name of the location. To set the `location` attribute: * provide…
- `--filter`: Apply a Boolean filter _EXPRESSION_ to each resource item to be listed. If the…

Flags: `--limit`, `--page-size`, `--sort-by`, `--uri`
