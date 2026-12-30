# `gcloud network-security intercept-deployments`

Manage Intercept Deployment resources. Back to [index](index.md).

### `create`  ⚠️ write

Create an Intercept Deployment.

```bash
gcloud network-security intercept-deployments create INTERCEPT_DEPLOYMENT --forwarding-rule --intercept-deployment-group
gcloud network-security intercept-deployments create my-deployment --project=my-project --location=us-central1-a --deployment-group-location=global
gcloud network-security intercept-deployments create my-deployment --project=my-project --location=us-central1-a
```

- `--forwarding-rule`: ID of the forwardingRule or fully qualified identifier for the forwardingRule.…
- `--intercept-deployment-group`: ID of the intercept deployment group or fully qualified identifier for the…
- `--location`: Location of the intercept deployment. To set the `location` attribute: *…

Flags: `--async`, `--description`, `--forwarding-rule-location`, `--intercept-deployment-group-location`, `--labels`, `--max-wait`

### `delete`  ⚠️ write

Delete an Intercept Deployment.

```bash
gcloud network-security intercept-deployments delete INTERCEPT_DEPLOYMENT
gcloud network-security intercept-deployments delete my-deployment --location=us-central1-a --project=my-project
```

- `--location`: Location of the intercept deployment. To set the `location` attribute: *…

Flags: `--async`, `--max-wait`

### `describe`

Describe an Intercept Deployment.

```bash
gcloud network-security intercept-deployments describe INTERCEPT_DEPLOYMENT
gcloud network-security intercept-deployments describe my-deployment --location=us-central1-a --project=my-project
gcloud network-security intercept-deployments describe projects/my-project/locations/us-central1-a/interceptDeployments/my-deployment
```

- `--location`: Location of the intercept deployment. To set the `location` attribute: *…

### `list`

List Intercept Deployments.

```bash
gcloud network-security intercept-deployments list
gcloud network-security intercept-deployments list --project=my-project --location=us-central1-a
gcloud network-security intercept-deployments list --project=my-project --location=-
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update an Intercept Deployment.

```bash
gcloud network-security intercept-deployments update INTERCEPT_DEPLOYMENT
gcloud network-security intercept-deployments update my-deployment --project=my-project --location=us-central1-a --update-labels=k1=v1,k2=v2
gcloud network-security intercept-deployments update my-deployment --project=my-project --location=us-central1-a --remove-labels=k3,k4
```

- `--location`: Location of the intercept deployment. To set the `location` attribute: *…
- `--update-labels`: List of label KEY=VALUE pairs to update. If a label exists, its value is…
- `--remove-labels`: List of label keys to remove. If a label does not exist it is silently…

Flags: `--async`, `--description`, `--max-wait` (+1 more: `--help`)
