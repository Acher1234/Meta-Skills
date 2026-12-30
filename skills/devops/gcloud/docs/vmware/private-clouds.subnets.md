# `gcloud vmware private-clouds subnets`

Manage vmware subnets in Google Cloud VMware Engine. Back to [index](index.md).

### `describe`

Describe a subnet in a VMware Engine private cloud.

```bash
gcloud vmware private-clouds subnets describe SUBNET
gcloud vmware private-clouds subnets describe my-subnet --private-cloud=my-private-cloud --location=us-west1-a --project=my-project
gcloud vmware private-clouds subnets describe my-subnet --private-cloud=my-private-cloud
```

- `--location`: Location of the private cloud or cluster. To set the `location` attribute: *…
- `--private-cloud`: VMware Engine private cloud. To set the `private-cloud` attribute: * provide…

### `list`

List subnets in a VMware Engine private cloud.

```bash
gcloud vmware private-clouds subnets list --private-cloud
gcloud vmware private-clouds subnets list --private-cloud=my-privatecloud --location=us-east2-b --project=my-project
gcloud vmware private-clouds subnets list --private-cloud=my-privatecloud
```

- `--private-cloud`: ID of the private cloud or fully qualified identifier for the private cloud.…
- `--location`: Location of the private cloud or cluster. To set the `location` attribute: *…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a subnet.

```bash
gcloud vmware private-clouds subnets update SUBNET --ip-cidr-range
gcloud vmware private-clouds subnets update my-subnet --private-cloud=my-private-cloud --location=us-west1 --project=my-project --ip-cidr-range=10.0.0.0/24
gcloud vmware private-clouds subnets update my-subnet --private-cloud=my-private-cloud --ip-cidr-range=10.0.0.0/24
```

- `--ip-cidr-range`: Updated IP CIDR range for this subnet.
- `--location`: Location of the private cloud or cluster. To set the `location` attribute: *…
- `--private-cloud`: VMware Engine private cloud. To set the `private-cloud` attribute: * provide…
