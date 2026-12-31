# `gcloud network-connectivity spokes gateways advertised-routes`

Manage gateway advertised routes. Back to [index](index.md).

### `create`  ⚠️ write

Create a new gateway advertised route.

```bash
gcloud network-connectivity spokes gateways advertised-routes create GATEWAY_ADVERTISED_ROUTE (--advertise-to-hub) --ip-range
gcloud network-connectivity spokes gateways advertised-routes create my-route --spoke=my-gateway --region=us-central1 --ip-range=10.0.1.0/24
```

- `--advertise-to-hub`: The gateway should advertise this route toward the hub.
- `--ip-range`: Advertise this IP range.
- `--region`: The location Id. To set the `region` attribute: * provide the argument…
- `--spoke`: Id of the spoke. To set the `spoke` attribute: * provide the argument…

Flags: `--async`, `--description`, `--labels`, `--priority`

### `delete`  ⚠️ write

Delete a gateway advertised route.

```bash
gcloud network-connectivity spokes gateways advertised-routes delete GATEWAY_ADVERTISED_ROUTE
gcloud network-connectivity spokes gateways advertised-routes delete my-route --region=us-central1 --spoke=my-spoke
```

- `--region`: The location Id. To set the `region` attribute: * provide the argument…
- `--spoke`: Id of the spoke. To set the `spoke` attribute: * provide the argument…

Flags: `--async`

### `describe`

Describe a gateway advertised route.

```bash
gcloud network-connectivity spokes gateways advertised-routes describe GATEWAY_ADVERTISED_ROUTE
gcloud network-connectivity spokes gateways advertised-routes describe my-route --region=us-central1 --spoke=my-gateway
```

- `--region`: The location Id. To set the `region` attribute: * provide the argument…
- `--spoke`: Id of the spoke. To set the `spoke` attribute: * provide the argument…

### `list`

List gateway advertised routes.

```bash
gcloud network-connectivity spokes gateways advertised-routes list
gcloud network-connectivity spokes gateways advertised-routes list --region=- --spoke=-
gcloud network-connectivity spokes gateways advertised-routes list --region=us-central1
```

- `--region`: The location ID. To set the `region` attribute: * provide the argument…
- `--spoke`: ID of the spoke or fully qualified identifier for the spoke. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`
