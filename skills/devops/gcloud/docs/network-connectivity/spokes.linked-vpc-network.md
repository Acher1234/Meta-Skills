# `gcloud network-connectivity spokes linked-vpc-network`

Manage VPC spokes. Back to [index](index.md).

### `create`  ⚠️ write

Create a new VPC spoke.

```bash
gcloud network-connectivity spokes linked-vpc-network create SPOKE --hub --vpc-network
gcloud network-connectivity spokes linked-vpc-network create myspoke --hub=https://www.googleapis.com/networkconnectivity/v1/projects/my-project/locations/global/hubs/my-hub         --global         --vpc-network=https://www.googleapis.com/compute/v1/projects/my-project/global/networks/my-vpc
```

- `--hub`: Hub that the spoke will attach to. The hub must already exist.
- `--vpc-network`: VPC network that the spoke provides connectivity to. The resource must already…
- `--global`: Indicates that the spoke is global.

Flags: `--async`, `--description`, `--exclude-export-ranges`, `--group`, `--include-export-ranges`, `--labels`

### `update`  ⚠️ write

Update a VPC spoke.

```bash
gcloud network-connectivity spokes linked-vpc-network update SPOKE
gcloud network-connectivity spokes linked-vpc-network update myspoke --global --description="new spoke description"
```

- `--global`: Indicates that the spoke is global.
- `--description`: New description of the spoke.

Flags: `--async`, `--exclude-export-ranges`, `--include-export-ranges` (+3 more: `--help`)
