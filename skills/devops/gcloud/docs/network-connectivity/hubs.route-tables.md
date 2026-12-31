# `gcloud network-connectivity hubs route-tables`

Manage Network Connectivity Center route tables. Back to [index](index.md).

### `describe`

Describe a route table.

```bash
gcloud network-connectivity hubs route-tables describe ROUTE_TABLE
gcloud network-connectivity hubs route-tables describe my-route-table
```

Flags: `--hub`

### `list`

List route tables.

```bash
gcloud network-connectivity hubs route-tables list
gcloud network-connectivity hubs route-tables list --hub=-
gcloud network-connectivity hubs route-tables list --hub=my-hub
```

- `--hub`: ID of the hub or fully qualified identifier for the hub. To set the `hub`…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`
