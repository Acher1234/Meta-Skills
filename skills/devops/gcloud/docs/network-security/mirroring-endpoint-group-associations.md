# `gcloud network-security mirroring-endpoint-group-associations`

Manage Mirroring Endpoint Group Association resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a Mirroring Endpoint Group Association.

```bash
gcloud network-security mirroring-endpoint-group-associations create MIRRORING_ENDPOINT_GROUP_ASSOCIATION --mirroring-endpoint-group --network
gcloud network-security mirroring-endpoint-group-associations create my-association --project=my-project --location=global --mirroring-endpoint-group=my-endpoint-group --network=my-network
gcloud network-security mirroring-endpoint-group-associations create my-association --project=my-project --location=global --mirroring-endpoint-group=my-endpoint-group --network=projects/my-project/global/networks/my-network
```

- `--mirroring-endpoint-group`: ID of the mirroring endpoint group or fully qualified identifier for the…
- `--network`: ID of the network or fully qualified identifier for the network. To set the…
- `--location`: Location of the mirroring endpoint group association. To set the `location`…

Flags: `--async`, `--labels`, `--max-wait`, `--mirroring-endpoint-group-location`

### `delete`  ⚠️ write

Delete a Mirroring Endpoint Group Association.

```bash
gcloud network-security mirroring-endpoint-group-associations delete MIRRORING_ENDPOINT_GROUP_ASSOCIATION
gcloud network-security mirroring-endpoint-group-associations delete my-association --project=my-project --location=global
gcloud network-security mirroring-endpoint-group-associations delete projects/my-project/locations/global/mirroringEndpointGroupAssociations/my-association
```

- `--location`: Location of the mirroring endpoint group association. To set the `location`…

Flags: `--async`, `--max-wait`

### `describe`

Describe a Mirroring Endpoint Group Association.

```bash
gcloud network-security mirroring-endpoint-group-associations describe MIRRORING_ENDPOINT_GROUP_ASSOCIATION
gcloud network-security mirroring-endpoint-group-associations describe my-association --project=my-project --location=global
gcloud network-security mirroring-endpoint-group-associations describe projects/my-project/locations/global/mirroringEndpointGroupAssociations/my-association
```

- `--location`: Location of the mirroring endpoint group association. To set the `location`…

### `list`

List Mirroring Endpoint Group Associations.

```bash
gcloud network-security mirroring-endpoint-group-associations list
gcloud network-security mirroring-endpoint-group-associations list --project=my-project --location=global
gcloud network-security mirroring-endpoint-group-associations list --location=global
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a Mirroring Endpoint Group Association.

```bash
gcloud network-security mirroring-endpoint-group-associations update MIRRORING_ENDPOINT_GROUP_ASSOCIATION
gcloud network-security mirroring-endpoint-group-associations update my-association --project=my-project --location=global --update-labels=k1=v1,k2=v2
gcloud network-security mirroring-endpoint-group-associations update my-association --project=my-project --location=global --remove-labels=k3,k4
```

- `--location`: Location of the mirroring endpoint group association. To set the `location`…
- `--update-labels`: List of label KEY=VALUE pairs to update. If a label exists, its value is…
- `--remove-labels`: List of label keys to remove. If a label does not exist it is silently…

Flags: `--async`, `--max-wait` (+1 more: `--help`)
