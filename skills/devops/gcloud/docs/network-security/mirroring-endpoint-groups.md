# `gcloud network-security mirroring-endpoint-groups`

Manage Mirroring Endpoint Group resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a Mirroring Endpoint Group.

```bash
gcloud network-security mirroring-endpoint-groups create MIRRORING_ENDPOINT_GROUP
gcloud network-security mirroring-endpoint-groups create my-endpoint-group --project=my-project --location=global --mirroring-deployment-group=my-deployment-group
gcloud network-security mirroring-endpoint-groups create my-endpoint-group --project=my-project --location=global
```

- `--location`: Location of the mirroring endpoint group. To set the `location` attribute: *…
- `--mirroring-deployment-group`: ID of the mirroring deployment group or fully qualified identifier for the…

Flags: `--async`, `--description`, `--labels`, `--max-wait`, `--mirroring-deployment-group-location`, `--mirroring-deployment-group-project`

### `delete`  ⚠️ write

Delete a Mirroring Endpoint Group.

```bash
gcloud network-security mirroring-endpoint-groups delete MIRRORING_ENDPOINT_GROUP
gcloud network-security mirroring-endpoint-groups delete my-endpoint-group --project=my-project --location=global
gcloud network-security mirroring-endpoint-groups delete projects/my-project/locations/global/mirroringEndpointGroups/my-endpoint-group
```

- `--location`: Location of the mirroring endpoint group. To set the `location` attribute: *…

Flags: `--async`, `--max-wait`

### `describe`

Describe a Mirroring Endpoint Group.

```bash
gcloud network-security mirroring-endpoint-groups describe MIRRORING_ENDPOINT_GROUP
gcloud network-security mirroring-endpoint-groups describe my-endpoint-group --project=my-project --location=global
gcloud network-security mirroring-endpoint-groups describe projects/my-project/locations/global/mirroringEndpointGroups/my-endpoint-group
```

- `--location`: Location of the mirroring endpoint group. To set the `location` attribute: *…

### `list`

List Mirroring Endpoint Groups.

```bash
gcloud network-security mirroring-endpoint-groups list
gcloud network-security mirroring-endpoint-groups list --project=my-project --location=global
gcloud network-security mirroring-endpoint-groups list --location=global
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a Mirroring Endpoint Group.

```bash
gcloud network-security mirroring-endpoint-groups update MIRRORING_ENDPOINT_GROUP
gcloud network-security mirroring-endpoint-groups update my-endpoint-group --project=my-project --location=us-central1-a --update-labels=k1=v1,k2=v2
gcloud network-security mirroring-endpoint-groups update my-endpoint-group --project=my-project --location=us-central1-a --remove-labels=k3,k4
```

- `--location`: Location of the mirroring endpoint group. To set the `location` attribute: *…
- `--update-labels`: List of label KEY=VALUE pairs to update. If a label exists, its value is…
- `--remove-labels`: List of label keys to remove. If a label does not exist it is silently…

Flags: `--async`, `--description`, `--max-wait` (+1 more: `--help`)
