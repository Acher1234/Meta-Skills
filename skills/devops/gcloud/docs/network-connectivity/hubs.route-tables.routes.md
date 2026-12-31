# `gcloud network-connectivity hubs route-tables routes`

Manage Network Connectivity Center routes. Back to [index](index.md).

### `describe`

Describe a route.

```bash
gcloud network-connectivity hubs route-tables routes describe ROUTE
gcloud network-connectivity hubs route-tables routes describe my-route
```

Flags: `--hub`, `--route-table`

### `list`

List routes.

```bash
gcloud network-connectivity hubs route-tables routes list
gcloud network-connectivity hubs route-tables routes list --hub=- --route_table=-
gcloud network-connectivity hubs route-tables routes list --hub=my-hub --route_table=my-route-table
```

- `--hub`: Id of the hub. To set the `hub` attribute: * provide the argument…

Flags: `--effective-location`, `--filter`, `--limit`, `--page-size`, `--route-table`, `--sort-by`
