# `gcloud network-security mirroring-deployments`

Manage Mirroring Deployment resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a Mirroring Deployment.

```bash
gcloud network-security mirroring-deployments create MIRRORING_DEPLOYMENT --forwarding-rule --mirroring-deployment-group
gcloud network-security mirroring-deployments create my-deployment --project=my-project --location=us-central1-a --deployment-group-location=global
gcloud network-security mirroring-deployments create my-deployment --project=my-project --location=us-central1-a
```

- `--forwarding-rule`: ID of the forwardingRule or fully qualified identifier for the forwardingRule.…
- `--mirroring-deployment-group`: ID of the mirroring deployment group or fully qualified identifier for the…
- `--location`: Location of the mirroring deployment. To set the `location` attribute: *…

Flags: `--async`, `--description`, `--forwarding-rule-location`, `--labels`, `--max-wait`, `--mirroring-deployment-group-location`

### `delete`  ⚠️ write

Delete a Mirroring Deployment.

```bash
gcloud network-security mirroring-deployments delete MIRRORING_DEPLOYMENT
gcloud network-security mirroring-deployments delete my-deployment --location=us-central1-a --project=my-project
```

- `--location`: Location of the mirroring deployment. To set the `location` attribute: *…

Flags: `--async`, `--max-wait`

### `describe`

Describe a Mirroring Deployment.

```bash
gcloud network-security mirroring-deployments describe MIRRORING_DEPLOYMENT
gcloud network-security mirroring-deployments describe my-deployment --location=us-central1-a --project=my-project
gcloud network-security mirroring-deployments describe projects/my-project/locations/us-central1-a/mirroringDeployments/my-deployment
```

- `--location`: Location of the mirroring deployment. To set the `location` attribute: *…

### `list`

List Mirroring Deployments.

```bash
gcloud network-security mirroring-deployments list
gcloud network-security mirroring-deployments list --project=my-project --location=us-central1-a
gcloud network-security mirroring-deployments list --project=my-project --location=-
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a Mirroring Deployment.

```bash
gcloud network-security mirroring-deployments update MIRRORING_DEPLOYMENT
gcloud network-security mirroring-deployments update my-deployment --project=my-project --location=us-central1-a --update-labels=k1=v1,k2=v2
gcloud network-security mirroring-deployments update my-deployment --project=my-project --location=us-central1-a --remove-labels=k3,k4
```

- `--location`: Location of the mirroring deployment. To set the `location` attribute: *…
- `--update-labels`: List of label KEY=VALUE pairs to update. If a label exists, its value is…
- `--remove-labels`: List of label keys to remove. If a label does not exist it is silently…

Flags: `--async`, `--description`, `--max-wait` (+1 more: `--help`)
