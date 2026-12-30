# `gcloud vmware network-peerings`

Manage VMware Engine VPC peering using Google Cloud VMware Engine. Back to [index](index.md).

### `create`  ⚠️ write

Create a VMware Engine VPC network peering.

```bash
gcloud vmware network-peerings create NETWORK_PEERING --peer-network --peer-network-type --vmware-engine-network
gcloud vmware network-peerings create new-peering --vmware-engine-network=my-vmware-engine-network --peer-network=another-vmware-engine-network --peer-network-type=VMWARE_ENGINE_NETWORK --peer-project=another-project
```

- `--vmware-engine-network`: ID of the VMware Engine network to attach the new peering to.
- `--peer-network`: ID of the network to peer with the VMware Engine network. The peer network can…
- `--peer-network-type`: Type of the VPC network to peer with the VMware Engine network.…
- `--location`: The resource name of the location. To set the `location` attribute: * provide…
- `--peer-project`: Project ID or project number of the peer network. Use this flag when the peer…

Flags: `--async`, `--description`, `--exchange-subnet-routes`, `--export-custom-routes`, `--export-custom-routes-with-public-ip`, `--import-custom-routes`, `--import-custom-routes-with-public-ip`, `--peer-mtu`, `--vmware-engine-network-project`

### `delete`

Delete a Google Cloud VMware Engine VPC network peering.

```bash
gcloud vmware network-peerings delete NETWORK_PEERING
gcloud vmware network-peerings delete my-peering
```

- `--location`: The resource name of the location. To set the `location` attribute: * provide…

Flags: `--async`

### `describe`

Describe a Google Cloud VMware Engine VPC network peering.

```bash
gcloud vmware network-peerings describe NETWORK_PEERING
gcloud vmware network-peerings describe new-peering
```

- `--location`: The resource name of the location. To set the `location` attribute: * provide…

### `list`

List Google Cloud VMware Engine VPC network peerings.

```bash
gcloud vmware network-peerings list
gcloud vmware network-peerings list --filter="createTime > 2021-04-12T00:00:00.00Z" --sort-by=createTime
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--filter`: Apply a Boolean filter _EXPRESSION_ to each resource item to be listed. If the…
- `--sort-by`: Comma-separated list of resource field key names to sort by. The default order…

Flags: `--limit`, `--page-size`, `--uri`

### `update`  ⚠️ write

Update a Google Cloud VMware Engine VPC network peering.

```bash
gcloud vmware network-peerings update NETWORK_PEERING
gcloud vmware network-peerings update my-peering --description="Example description"
```

- `--location`: The resource name of the location. To set the `location` attribute: * provide…
- `--description`: Updated description for this VPC network peering.

Flags: `--async`
