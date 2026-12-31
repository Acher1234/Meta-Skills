# `gcloud vmware network-policies`

Manage VMware Engine network policies in Google Cloud VMware Engine. Back to [index](index.md).

### `create`  ⚠️ write

Create a VMware Engine network policy.

```bash
gcloud vmware network-policies create NETWORK_POLICY --edge-services-cidr --vmware-engine-network
gcloud vmware network-policies create my-network-policy --location=us-west2 --project=my-project --vmware-engine-network=my-vmware-engine-network --edge-services-cidr=192.168.0.0/26 --internet-access --no-external-ip-access
gcloud vmware network-policies create my-network-policy --vmware-engine-network=my-vmware-engine-network --edge-services-cidr=192.168.0.0/26 --internet-access
```

- `--vmware-engine-network`: Resource ID of the VMware Engine network to attach the new policy to.
- `--edge-services-cidr`: IP address range to use for internet access and external IP access gateways,…
- `--location`: The resource name of the location. To set the `location` attribute: * provide…
- `--internet-access`: Enable or disable network service that allows VMware workloads to access the…

Flags: `--async`, `--description`, `--external-ip-access`

### `delete`  ⚠️ write

Delete a VMware Engine network policy.

```bash
gcloud vmware network-policies delete NETWORK_POLICY
gcloud vmware network-policies delete my-network-policy --location=us-west2 --project=my-project
gcloud vmware network-policies delete my-network-policy
```

- `--location`: The resource name of the location. To set the `location` attribute: * provide…

Flags: `--async`

### `describe`

Describe a VMware Engine network policy.

```bash
gcloud vmware network-policies describe NETWORK_POLICY
gcloud vmware network-policies describe my-network-policy --location=us-west2 --project=my-project
gcloud vmware network-policies describe my-network-policy
```

- `--location`: The resource name of the location. To set the `location` attribute: * provide…

### `list`

List VMware Engine network policies.

```bash
gcloud vmware network-policies list
gcloud vmware network-policies list --location=us-west2 --project=my-project --sort-by=~create_time
gcloud vmware network-policies list  --sort-by=~create_time
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--sort-by`: Comma-separated list of resource field key names to sort by. The default order…

Flags: `--filter`, `--limit`, `--page-size`, `--uri`

### `update`  ⚠️ write

Update a VMware Engine network policy.

```bash
gcloud vmware network-policies update NETWORK_POLICY
gcloud vmware network-policies update my-network-policy --location=us-west2 --project=my-project --no-external-ip-access
gcloud vmware network-policies update my-network-policy --no-external-ip-access
```

- `--location`: The resource name of the location. To set the `location` attribute: * provide…

Flags: `--async`, `--description`, `--edge-services-cidr`, `--external-ip-access`, `--internet-access`
