# `gcloud vmware private-clouds management-dns-zone-bindings`

Manage Management DNS zone bindings in Google Cloud VMware Engine. Back to [index](index.md).

### `create`  ⚠️ write

Create a management DNS zone binding.

```bash
gcloud vmware private-clouds management-dns-zone-bindings create MANAGEMENT_DNS_ZONE_BINDING (--vmware-engine-network \| --vpc-network)
gcloud vmware private-clouds management-dns-zone-bindings create my-mgmt-dns-zone-binding --project=my-project --private-cloud=my-private-cloud --location=us-east2-b --vmware-engine-network=projects/my-project/locations/global/vmwareEngineNetworks/sample-vmware-engine-network
gcloud vmware private-clouds management-dns-zone-bindings create my-mgmt-dns-zone-binding --private-cloud=my-private-cloud --vmware-engine-network=projects/my-project/locations/global/vmwareEngineNetworks/sample-vmware-engine-network
```

- `--vpc-network`: Resource name of the Google Cloud VPC network to bind to the management DNS…
- `--vmware-engine-network`: Resource name of VMware Engine network to bind to the management DNS zone of…
- `--location`: Location of the private cloud or cluster. To set the `location` attribute: *…
- `--private-cloud`: VMware Engine private cloud. To set the `private-cloud` attribute: * provide…

Flags: `--async`, `--description`

### `delete`  ⚠️ write

Delete a management DNS zone binding.

```bash
gcloud vmware private-clouds management-dns-zone-bindings delete MANAGEMENT_DNS_ZONE_BINDING
gcloud vmware private-clouds management-dns-zone-bindings delete my-mgmt-dns-zone-binding --project=my-project --private-cloud=my-private-cloud --location=us-east2-b
gcloud vmware private-clouds management-dns-zone-bindings delete my-mgmt-dns-zone-binding --private-cloud=my-private-cloud
```

- `--location`: Location of the private cloud or cluster. To set the `location` attribute: *…
- `--private-cloud`: VMware Engine private cloud. To set the `private-cloud` attribute: * provide…

Flags: `--async`

### `describe`

Describe a management DNS zone binding.

```bash
gcloud vmware private-clouds management-dns-zone-bindings describe MANAGEMENT_DNS_ZONE_BINDING
gcloud vmware private-clouds management-dns-zone-bindings describe my-mgmt-dns-zone-binding --project=my-project --private-cloud=my-private-cloud --location=us-east2-b
gcloud vmware private-clouds management-dns-zone-bindings describe my-mgmt-dns-zone-binding --private-cloud=my-private-cloud
```

- `--location`: Location of the private cloud or cluster. To set the `location` attribute: *…
- `--private-cloud`: VMware Engine private cloud. To set the `private-cloud` attribute: * provide…

### `list`

List management DNS zone bindings in a VMware Engine private cloud.

```bash
gcloud vmware private-clouds management-dns-zone-bindings list --private-cloud
gcloud vmware private-clouds management-dns-zone-bindings list --private-cloud=my-private-cloud --project=my-project --location=us-east2-b
```

- `--private-cloud`: ID of the private cloud or fully qualified identifier for the private cloud.…
- `--location`: Location of the private cloud or cluster. To set the `location` attribute: *…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `repair`  ⚠️ write

Repair a management DNS zone binding.

```bash
gcloud vmware private-clouds management-dns-zone-bindings repair MANAGEMENT_DNS_ZONE_BINDING
gcloud vmware private-clouds management-dns-zone-bindings repair my-mgmt-dns-zone-binding --project=my-project --private-cloud=my-private-cloud --location=us-east2-b
gcloud vmware private-clouds management-dns-zone-bindings repair my-mgmt-dns-zone-binding --private-cloud=my-private-cloud
```

- `--location`: Location of the private cloud or cluster. To set the `location` attribute: *…
- `--private-cloud`: VMware Engine private cloud. To set the `private-cloud` attribute: * provide…

Flags: `--async`

### `update`  ⚠️ write

Update a management DNS zone binding.

```bash
gcloud vmware private-clouds management-dns-zone-bindings update MANAGEMENT_DNS_ZONE_BINDING --description
gcloud vmware private-clouds management-dns-zone-bindings update my-mgmt-dns-zone-binding --project=my-project --private-cloud=my-private-cloud --location=us-east2-b --description="New Description"
gcloud vmware private-clouds management-dns-zone-bindings update my-mgmt-dns-zone-binding --private-cloud=my-private-cloud --description="New Description"
```

- `--description`: Text describing the binding resource that represents the network getting bound…
- `--location`: Location of the private cloud or cluster. To set the `location` attribute: *…
- `--private-cloud`: VMware Engine private cloud. To set the `private-cloud` attribute: * provide…

Flags: `--async`
