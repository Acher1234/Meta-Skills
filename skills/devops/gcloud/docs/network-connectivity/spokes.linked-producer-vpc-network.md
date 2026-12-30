# `gcloud network-connectivity spokes linked-producer-vpc-network`

Manage Producer VPC spokes. Back to [index](index.md).

### `create`  ⚠️ write

Create a new Producer VPC spoke.

```bash
gcloud network-connectivity spokes linked-producer-vpc-network create SPOKE --hub --network --peering
gcloud network-connectivity spokes linked-producer-vpc-network create myspoke --hub=https://www.googleapis.com/networkconnectivity/v1/projects/my-project/locations/global/hubs/my-hub       --global       --network=https://www.googleapis.com/compute/v1/projects/my-project/global/networks/my-vpc       --peering=my-peering-name
```

- `--hub`: Hub that the spoke will attach to. The hub must already exist.
- `--network`: Your VPC network that contains the peering to the Producer VPC, which this…
- `--peering`: Peering between your network and the Producer VPC, which this spoke connects…
- `--global`: Indicates that the spoke is global.

Flags: `--async`, `--description`, `--exclude-export-ranges`, `--group`, `--include-export-ranges`, `--labels`

### `update`  ⚠️ write

Update a Producer VPC spoke.

```bash
gcloud network-connectivity spokes linked-producer-vpc-network update SPOKE
gcloud network-connectivity spokes linked-producer-vpc-network update myspoke --global --description="new spoke description"
```

- `--global`: Indicates that the spoke is global.
- `--description`: New description of the spoke.

Flags: `--async`, `--exclude-export-ranges`, `--include-export-ranges` (+3 more: `--help`)
