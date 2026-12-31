# `gcloud network-security intercept-endpoint-groups`

Manage Intercept Endpoint Group resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a Intercept Endpoint Group.

```bash
gcloud network-security intercept-endpoint-groups create INTERCEPT_ENDPOINT_GROUP --intercept-deployment-group
gcloud network-security intercept-endpoint-groups create my-endpoint-group --project=my-project --location=global --intercept-deployment-group=my-deployment-group
gcloud network-security intercept-endpoint-groups create my-endpoint-group --project=my-project --location=global
```

- `--intercept-deployment-group`: ID of the intercept deployment group or fully qualified identifier for the…
- `--location`: Location of the intercept endpoint group. To set the `location` attribute: *…

Flags: `--async`, `--description`, `--intercept-deployment-group-location`, `--intercept-deployment-group-project`, `--labels`, `--max-wait`

### `delete`  ⚠️ write

Delete a Intercept Endpoint Group.

```bash
gcloud network-security intercept-endpoint-groups delete INTERCEPT_ENDPOINT_GROUP
gcloud network-security intercept-endpoint-groups delete my-endpoint-group --project=my-project --location=global
gcloud network-security intercept-endpoint-groups delete projects/my-project/locations/global/interceptEndpointGroups/my-endpoint-group
```

- `--location`: Location of the intercept endpoint group. To set the `location` attribute: *…

Flags: `--async`, `--max-wait`

### `describe`

Describe a Intercept Endpoint Group.

```bash
gcloud network-security intercept-endpoint-groups describe INTERCEPT_ENDPOINT_GROUP
gcloud network-security intercept-endpoint-groups describe my-endpoint-group --project=my-project --location=global
gcloud network-security intercept-endpoint-groups describe projects/my-project/locations/global/interceptEndpointGroups/my-endpoint-group
```

- `--location`: Location of the intercept endpoint group. To set the `location` attribute: *…

### `list`

List Intercept Endpoint Groups.

```bash
gcloud network-security intercept-endpoint-groups list
gcloud network-security intercept-endpoint-groups list --project=my-project --location=global
gcloud network-security intercept-endpoint-groups list --location=global
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a Intercept Endpoint Group.

```bash
gcloud network-security intercept-endpoint-groups update INTERCEPT_ENDPOINT_GROUP
gcloud network-security intercept-endpoint-groups update my-endpoint-group --project=my-project --location=us-central1-a --update-labels=k1=v1,k2=v2
gcloud network-security intercept-endpoint-groups update my-endpoint-group --project=my-project --location=us-central1-a --remove-labels=k3,k4
```

- `--location`: Location of the intercept endpoint group. To set the `location` attribute: *…
- `--update-labels`: List of label KEY=VALUE pairs to update. If a label exists, its value is…
- `--remove-labels`: List of label keys to remove. If a label does not exist it is silently…

Flags: `--async`, `--description`, `--max-wait` (+1 more: `--help`)
