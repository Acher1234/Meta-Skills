# `gcloud edge-cloud networking subnets`

Manage Distributed Cloud Edge Network subnets. Back to [index](index.md).

### `create`  ⚠️ write

Create a Distributed Cloud Edge Network subnet.

```bash
gcloud edge-cloud networking subnets create SUBNET --network
gcloud edge-cloud networking subnets create my-subnet --network=my-network --location=us-central1 --zone=us-central1-edge-den1 --ipv4-range=192.168.1.1/24,172.10.10.1/24 --ipv6-range=2001:db8::1/64,4001:230::1/64 --vlan-id=100 --bonding-type=bonded
```

- `--network`: The network that this subnetwork belongs to.
- `--location`: The global location name. To set the `location` attribute: * provide the…
- `--zone`: The name of the Google Distributed Cloud Edge zone. To set the `zone`…
- `--ipv4-range`: The ranges of ipv4 addresses that are owned by this subnetwork in CIDR format.
- `--ipv6-range`: The ranges of ipv6 addresses that are owned by this subnetwork in CIDR format.

Flags: `--async`, `--description`, `--labels`, `--vlan-id`

### `delete`  ⚠️ write

Delete a Distributed Cloud Edge Network subnet.

```bash
gcloud edge-cloud networking subnets delete SUBNET
gcloud edge-cloud networking subnets delete my-subnet --location=us-central1 --zone=us-central1-edge-den1
```

- `--location`: The global location name. To set the `location` attribute: * provide the…
- `--zone`: The name of the Google Distributed Cloud Edge zone. To set the `zone`…

Flags: `--async`

### `describe`

Show details about the Distributed Cloud Edge Network subnet.

```bash
gcloud edge-cloud networking subnets describe SUBNET
gcloud edge-cloud networking subnets describe my-subnet --location=us-central1 --zone=us-central1-edge-den1
```

- `--location`: The global location name. To set the `location` attribute: * provide the…
- `--zone`: The name of the Google Distributed Cloud Edge zone. To set the `zone`…

### `list`

List Distributed Cloud Edge Network subnets.

```bash
gcloud edge-cloud networking subnets list --zone
gcloud edge-cloud networking subnets list --location=us-central1 --zone=us-central1-edge-den1
```

- `--zone`: ID of the zone or fully qualified identifier for the zone. To set the `zone`…
- `--location`: The global location name. To set the `location` attribute: * provide the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
