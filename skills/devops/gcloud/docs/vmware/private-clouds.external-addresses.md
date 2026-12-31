# `gcloud vmware private-clouds external-addresses`

Manage external IP addresses in Google Cloud VMware Engine. Back to [index](index.md).

### `create`  ⚠️ write

Create an external IP address.

```bash
gcloud vmware private-clouds external-addresses create EXTERNAL_ADDRESS --internal-ip
gcloud vmware private-clouds external-addresses create myip --project=my-project --private-cloud=my-private-cloud --location=us-east2-b --internal-ip=165.87.54.14 --description="A short description for the new external address"
gcloud vmware private-clouds external-addresses create myip --private-cloud=my-private-cloud --internal-ip=165.87.54.14 --description="A short description for the new external address"
```

- `--internal-ip`: internal ip address to which external address will be linked
- `--location`: Location of the private cloud or cluster. To set the `location` attribute: *…
- `--private-cloud`: VMware Engine private cloud. To set the `private-cloud` attribute: * provide…
- `--description`: Text describing the external address

Flags: `--async`

### `delete`  ⚠️ write

Delete external IP address from a VMware Engine private cloud.

```bash
gcloud vmware private-clouds external-addresses delete EXTERNAL_ADDRESS
gcloud vmware private-clouds external-addresses delete first-ip --private-cloud=my-privatecloud --location=us-east2-b --project=my-project
gcloud vmware private-clouds external-addresses delete first-ip --private-cloud=my-privatecloud
```

- `--location`: Location of the private cloud or cluster. To set the `location` attribute: *…
- `--private-cloud`: VMware Engine private cloud. To set the `private-cloud` attribute: * provide…

Flags: `--async`

### `describe`

Describe an external IP address in a VMware Engine private cloud.

```bash
gcloud vmware private-clouds external-addresses describe EXTERNAL_ADDRESS
gcloud vmware private-clouds external-addresses describe first-ip --private-cloud=my-privatecloud --location=us-east2-b --project=my-project
gcloud vmware private-clouds external-addresses describe first-ip --private-cloud=my-privatecloud
```

- `--location`: Location of the private cloud or cluster. To set the `location` attribute: *…
- `--private-cloud`: VMware Engine private cloud. To set the `private-cloud` attribute: * provide…

### `list`

List external IP addresses in a VMware Engine private cloud.

```bash
gcloud vmware private-clouds external-addresses list --private-cloud
gcloud vmware private-clouds external-addresses list --private-cloud=my-privatecloud --project=my-project --location=us-east2-b
```

- `--private-cloud`: ID of the private cloud or fully qualified identifier for the private cloud.…
- `--location`: Location of the private cloud or cluster. To set the `location` attribute: *…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update an external IP address in a VMware Engine private cloud.

```bash
gcloud vmware private-clouds external-addresses update EXTERNAL_ADDRESS
gcloud vmware private-clouds external-addresses update myip --project=my-project --private-cloud=my-private-cloud --location=us-west1-a --internal-ip=165.87.54.14 --description="Updated description for the external IP address"
gcloud vmware private-clouds external-addresses update myip --private-cloud=my-private-cloud --internal-ip=165.87.54.14 --description="Updated description for the external IP address"
```

- `--location`: Location of the private cloud or cluster. To set the `location` attribute: *…
- `--private-cloud`: VMware Engine private cloud. To set the `private-cloud` attribute: * provide…
- `--internal-ip`: Updated internal ip address for this external address
- `--description`: Updated description for this external address

Flags: `--async`
