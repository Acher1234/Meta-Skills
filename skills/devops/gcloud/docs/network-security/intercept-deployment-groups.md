# `gcloud network-security intercept-deployment-groups`

Manage Intercept Deployment Group resources. Back to [index](index.md).

### `create`  ⚠️ write

Create an Intercept Deployment Group.

```bash
gcloud network-security intercept-deployment-groups create INTERCEPT_DEPLOYMENT_GROUP --network
gcloud network-security intercept-deployment-groups create my-deployment-group --project=my-project --location=global --network=my-network
gcloud network-security intercept-deployment-groups create my-deployment-group --project=my-project --location=global
```

- `--network`: ID of the network or fully qualified identifier for the network. To set the…
- `--location`: Location of the intercept deployment group. To set the `location` attribute: *…

Flags: `--async`, `--description`, `--labels`, `--max-wait`

### `delete`  ⚠️ write

Delete an Intercept Deployment Group.

```bash
gcloud network-security intercept-deployment-groups delete INTERCEPT_DEPLOYMENT_GROUP
gcloud network-security intercept-deployment-groups delete my-deployment-group --project=my-project --location=global
gcloud network-security intercept-deployment-groups delete projects/my-project/locations/global/interceptDeploymentGroups/my-deployment-group
```

- `--location`: Location of the intercept deployment group. To set the `location` attribute: *…

Flags: `--async`, `--max-wait`

### `describe`

Describe an Intercept Deployment Group.

```bash
gcloud network-security intercept-deployment-groups describe INTERCEPT_DEPLOYMENT_GROUP
gcloud network-security intercept-deployment-groups describe my-deployment-group --project=my-project --location=global
gcloud network-security intercept-deployment-groups describe projects/my-project/locations/global/interceptDeploymentGroups/my-deployment-group
```

- `--location`: Location of the intercept deployment group. To set the `location` attribute: *…

### `list`

List Intercept Deployment Groups.

```bash
gcloud network-security intercept-deployment-groups list
gcloud network-security intercept-deployment-groups list --location=global --project=my-project
gcloud network-security intercept-deployment-groups list --location=global
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update an Intercept Deployment Group.

```bash
gcloud network-security intercept-deployment-groups update INTERCEPT_DEPLOYMENT_GROUP
gcloud network-security intercept-deployment-groups update my-deployment-group --project=my-project --location=global --update-labels=k1=v1,k2=v2
gcloud network-security intercept-deployment-groups update my-deployment-group --project=my-project --location=global --remove-labels=k3,k4
```

- `--location`: Location of the intercept deployment group. To set the `location` attribute: *…
- `--update-labels`: List of label KEY=VALUE pairs to update. If a label exists, its value is…
- `--remove-labels`: List of label keys to remove. If a label does not exist it is silently…

Flags: `--async`, `--description`, `--max-wait` (+1 more: `--help`)
