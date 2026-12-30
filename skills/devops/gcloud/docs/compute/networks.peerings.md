# `gcloud compute networks peerings`

List, create, and delete, and update VPC Network Peering. Back to [index](index.md).

### `cancel-request-delete`  ⚠️ write

Cancel deletion request of a Compute Engine network peering.

```bash
gcloud compute networks peerings cancel-request-delete NAME --network
```

- `--network`: The name of the network in the current project containing the peering.

Flags: `--async`

### `create`  ⚠️ write

Create a Compute Engine network peering.

```bash
gcloud compute networks peerings create NAME --network --peer-network
```

- `--network`: The name of the network in the current project to be peered with the peer…
- `--peer-network`: The name of the network to be peered with the current network.

Flags: `--async`, `--auto-create-routes`, `--export-custom-routes`, `--export-subnet-routes-with-public-ip`, `--import-custom-routes`, `--import-subnet-routes-with-public-ip`, `--peer-project`, `--stack-type` (+1 more: `--help`)

### `delete`  ⚠️ write

Delete a Compute Engine network peering.

```bash
gcloud compute networks peerings delete NAME --network
```

- `--network`: The name of the network in the current project containing the peering.

### `list`

List Google Compute Engine peerings.

```bash
gcloud compute networks peerings list
gcloud compute networks peerings list
gcloud compute networks peerings list --uri
```

- `--uri`: Print a list of resource URIs instead of the default output, and change the…

Flags: `--filter`, `--limit`, `--network`, `--page-size`, `--sort-by`

### `list-routes`

List received or advertised routes for a VPC network peering.

```bash
gcloud compute networks peerings list-routes NAME --direction --network --region
gcloud compute networks peerings list-routes peering-name         --network=network-name --region=us-central1 --direction=INCOMING
```

- `--region`: Region to list the routes for.
- `--network`: Name of the VPC network containing the specified peering connection (for…
- `--direction`: Direction of the routes to list. To list received routes, use `INCOMING`. To…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `request-delete`  ⚠️ write

Request deletion of a Compute Engine network peering.

```bash
gcloud compute networks peerings request-delete NAME --network
```

- `--network`: The name of the network in the current project containing the peering.

Flags: `--async`

### `update`  ⚠️ write

Update a Compute Engine network peering.

```bash
gcloud compute networks peerings update NAME --network
```

- `--network`: The name of the network in the current project to be peered with the peer…

Flags: `--export-custom-routes`, `--export-subnet-routes-with-public-ip`, `--import-custom-routes`, `--import-subnet-routes-with-public-ip`, `--stack-type` (+1 more: `--help`)
