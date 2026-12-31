# `gcloud network-connectivity regional-endpoints`

Manage Network Connectivity RegionalEndpoints. Back to [index](index.md).

### `create`  ⚠️ write

Create a new regional endpoint.

```bash
gcloud network-connectivity regional-endpoints create REGIONAL_ENDPOINT --target-google-api
gcloud network-connectivity regional-endpoints create my-regional-endpoint --region=us-central1 [--address=my-address] [--network=my-network] [--subnetwork=my-subnet] --target-google-api=my-target-endpoint [--enable-global-access]
```

- `--target-google-api`: The service endpoint the regional endpoint will connect to.
- `--region`: The location Id. To set the `region` attribute: * provide the argument…
- `--address`: The IP Address of the Regional Endpoint. When no address is provided, an IP…
- `--network`: Consumer's VPC network that this regional endpoint belongs to.
- `--subnetwork`: The name of the subnetwork from which the IP address will be allocated.

Flags: `--async`, `--description`, `--enable-global-access`, `--labels`

### `delete`  ⚠️ write

Delete a regional endpoint.

```bash
gcloud network-connectivity regional-endpoints delete REGIONAL_ENDPOINT
gcloud network-connectivity regional-endpoints delete my-regional-endpoint --region=us-central1
```

- `--region`: The location Id. To set the `region` attribute: * provide the argument…

Flags: `--async`

### `describe`

Describe a regional endpoint.

```bash
gcloud network-connectivity regional-endpoints describe REGIONAL_ENDPOINT
gcloud network-connectivity regional-endpoints describe my-regional-endpoint --region=us-central1 [--project=my-project]
```

- `--region`: The location Id. To set the `region` attribute: * provide the argument…

### `list`

List regional endpoints.

```bash
gcloud network-connectivity regional-endpoints list --region
gcloud network-connectivity regional-endpoints list --region=us-central1 [--project=my-project]
```

- `--region`: ID of the region or fully qualified identifier for the region. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`
