# `gcloud network-security intercept-endpoint-group-associations`

Manage Intercept Endpoint Group Association resources. Back to [index](index.md).

### `create`  ⚠️ write

Create an Intercept Endpoint Group Association.

```bash
gcloud network-security intercept-endpoint-group-associations create INTERCEPT_ENDPOINT_GROUP_ASSOCIATION --intercept-endpoint-group --network
gcloud network-security intercept-endpoint-group-associations create my-association --project=my-project --location=global --intercept-endpoint-group=my-endpoint-group --network=my-network
gcloud network-security intercept-endpoint-group-associations create my-association --project=my-project --location=global --intercept-endpoint-group=my-endpoint-group --network=projects/my-project/global/networks/my-network
```

- `--intercept-endpoint-group`: ID of the intercept endpoint group or fully qualified identifier for the…
- `--network`: ID of the network or fully qualified identifier for the network. To set the…
- `--location`: Location of the intercept endpoint group association. To set the `location`…

Flags: `--async`, `--intercept-endpoint-group-location`, `--labels`, `--max-wait`

### `delete`  ⚠️ write

Delete an Intercept Endpoint Group Association.

```bash
gcloud network-security intercept-endpoint-group-associations delete INTERCEPT_ENDPOINT_GROUP_ASSOCIATION
gcloud network-security intercept-endpoint-group-associations delete my-association --project=my-project --location=global
gcloud network-security intercept-endpoint-group-associations delete projects/my-project/locations/global/interceptEndpointGroupAssociations/my-association
```

- `--location`: Location of the intercept endpoint group association. To set the `location`…

Flags: `--async`, `--max-wait`

### `describe`

Describe an Intercept Endpoint Group Association.

```bash
gcloud network-security intercept-endpoint-group-associations describe INTERCEPT_ENDPOINT_GROUP_ASSOCIATION
gcloud network-security intercept-endpoint-group-associations describe my-association --project=my-project --location=global
gcloud network-security intercept-endpoint-group-associations describe projects/my-project/locations/global/interceptEndpointGroupAssociations/my-association
```

- `--location`: Location of the intercept endpoint group association. To set the `location`…

### `list`

List Intercept Endpoint Group Associations.

```bash
gcloud network-security intercept-endpoint-group-associations list
gcloud network-security intercept-endpoint-group-associations list --project=my-project --location=global
gcloud network-security intercept-endpoint-group-associations list --location=global
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update an Intercept Endpoint Group Association.

```bash
gcloud network-security intercept-endpoint-group-associations update INTERCEPT_ENDPOINT_GROUP_ASSOCIATION
gcloud network-security intercept-endpoint-group-associations update my-association --project=my-project --location=global --update-labels=k1=v1,k2=v2
gcloud network-security intercept-endpoint-group-associations update my-association --project=my-project --location=global --remove-labels=k3,k4
```

- `--location`: Location of the intercept endpoint group association. To set the `location`…
- `--update-labels`: List of label KEY=VALUE pairs to update. If a label exists, its value is…
- `--remove-labels`: List of label keys to remove. If a label does not exist it is silently…

Flags: `--async`, `--max-wait` (+1 more: `--help`)
