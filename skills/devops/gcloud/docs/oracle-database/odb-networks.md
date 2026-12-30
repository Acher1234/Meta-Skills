# `gcloud oracle-database odb-networks`

Manage Odb Network resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a new OdbNetwork.

```bash
gcloud oracle-database odb-networks create ODB_NETWORK --network
gcloud oracle-database odb-networks create my-odbnetwork --location=us-east4 --network=projects/my-project/locations/global/networks/default
gcloud oracle-database odb-networks create my-odbnetwork --location=us-east4 --network=projects/my-project/locations/global/networks/default --psc-interface-config-network-attachment=projects/my-project/regions/us-east4/networkAttachments/my-network-attachment
```

- `--network`: ID of the network or fully qualified identifier for the network. To set the…
- `--region`: The region id of the networkAttachment resource. To set the `region`…
- `--location`: The location id of the odbNetwork resource. To set the `location` attribute: *…
- `--psc-interface-config-network-attachment`: ID of the networkAttachment or fully qualified identifier for the…

Flags: `--async`, `--gcp-oracle-zone`, `--labels`, `--request-id`

### `delete`  ⚠️ write

Delete an OdbNetwork.

```bash
gcloud oracle-database odb-networks delete ODB_NETWORK
gcloud oracle-database odb-networks delete my-odbnetwork --location=us-east4
```

- `--location`: The location id of the odbNetwork resource. To set the `location` attribute: *…

Flags: `--async`, `--request-id`

### `describe`

Get details of an OdbNetwork.

```bash
gcloud oracle-database odb-networks describe ODB_NETWORK
gcloud oracle-database odb-networks describe my-odbnetwork --location=us-east4
```

- `--location`: The location id of the odbNetwork resource. To set the `location` attribute: *…

### `list`

List all OdbNetworks.

```bash
gcloud oracle-database odb-networks list --location
gcloud oracle-database odb-networks list --location=us-east4
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update an OdbNetwork.

```bash
gcloud oracle-database odb-networks update ODB_NETWORK
gcloud oracle-database odb-networks update my-odbnetwork --location=us-east4 --psc-interface-config-network-attachment=projects/my-project/regions/us-east4/networkAttachments/my-network-attachment
gcloud oracle-database odb-networks update my-odbnetwork --location=us-east4 --clear-service-connectivity-config
```

- `--region`: The region id of the networkAttachment resource. To set the `region`…
- `--location`: The location id of the odbNetwork resource. To set the `location` attribute: *…
- `--psc-interface-config-network-attachment`: ID of the networkAttachment or fully qualified identifier for the…
- `--clear-service-connectivity-config`: Set odbNetwork.serviceConnectivityConfig back to default value.

Flags: `--async`, `--labels`, `--request-id` (+4 more: `--help`)
