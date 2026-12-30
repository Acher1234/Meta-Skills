# `gcloud oracle-database odb-networks odb-subnets`

Manage Odb Subnet resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a new OdbSubnet.

```bash
gcloud oracle-database odb-networks odb-subnets create ODB_SUBNET --cidr-range --purpose
gcloud oracle-database odb-networks odb-subnets create my-odbsubnet --odb-network=my-odbnetwork --cidr-range=10.0.10.0/24 --purpose=CLIENT_SUBNET --location=us-east4
```

- `--cidr-range`: The CIDR range of the subnet.
- `--purpose`: Purpose of the subnet. _PURPOSE_ must be one of: *backup-subnet*::: Subnet to…
- `--location`: The location id of the odbSubnet resource. To set the `location` attribute: *…
- `--odb-network`: The odbNetwork id of the odbSubnet resource. To set the `odb-network`…

Flags: `--async`, `--labels`, `--request-id`

### `delete`  ⚠️ write

Delete an OdbSubnet.

```bash
gcloud oracle-database odb-networks odb-subnets delete ODB_SUBNET
gcloud oracle-database odb-networks odb-subnets delete my-odbsubnet --odb-network=my-odbnetwork --location=us-east4
```

- `--location`: The location id of the odbSubnet resource. To set the `location` attribute: *…
- `--odb-network`: The odbNetwork id of the odbSubnet resource. To set the `odb-network`…

Flags: `--async`, `--request-id`

### `describe`

Get details of an OdbSubnet.

```bash
gcloud oracle-database odb-networks odb-subnets describe ODB_SUBNET
gcloud oracle-database odb-networks odb-subnets describe my-odbsubnet --odb-network=my-odbnetwork --location=us-east4
```

- `--location`: The location id of the odbSubnet resource. To set the `location` attribute: *…
- `--odb-network`: The odbNetwork id of the odbSubnet resource. To set the `odb-network`…

### `list`

List all OdbSubnets.

```bash
gcloud oracle-database odb-networks odb-subnets list --odb-network
gcloud oracle-database odb-networks odb-subnets list --odb-network=my-odbnetwork --location=us-east4
```

- `--odb-network`: ID of the odbNetwork or fully qualified identifier for the odbNetwork. To set…
- `--location`: The location id of the odbNetwork resource. To set the `location` attribute: *…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update labels of an OdbSubnet.

```bash
gcloud oracle-database odb-networks odb-subnets update ODB_SUBNET
gcloud oracle-database odb-networks odb-subnets update my-odbsubnet --odb-network=my-odbnetwork --location=us-east4 --update-labels=env=prod,team=oasis
gcloud oracle-database odb-networks odb-subnets update my-odbsubnet --odb-network=my-odbnetwork --location=us-east4 --remove-labels=team
```

- `--location`: The location id of the odbSubnet resource. To set the `location` attribute: *…
- `--odb-network`: The odbNetwork id of the odbSubnet resource. To set the `odb-network`…
- `--update-labels`: Update labels value or add key value pair. Labels or tags associated with the…
- `--remove-labels`: Remove existing value from map labels. Sets `remove_labels` value. :::…

Flags: `--async`, `--labels`, `--request-id` (+1 more: `--help`)
