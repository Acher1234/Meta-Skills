# `gcloud compliance-manager cloud-control-deployments`

Manage Cloud Control Deployment resources. Back to [index](index.md).

### `describe`

Get a cloud control deployment.

```bash
gcloud compliance-manager cloud-control-deployments describe CLOUD_CONTROL_DEPLOYMENT
gcloud compliance-manager cloud-control-deployments describe my-cloud-control-deployment-id --organization=my-organization-id --location=global
gcloud compliance-manager cloud-control-deployments describe my-cloud-control-deployment-id --project=my-project-number --location=global
```

- `--location`: The location id of the cloudControlDeployment resource. To set the `location`…
- `--organization`: The organization id of the cloudControlDeployment resource. To set the…

### `list`

List Cloud Control Deployments.

```bash
gcloud compliance-manager cloud-control-deployments list --location
gcloud compliance-manager cloud-control-deployments list --organization=my-organization-id --location=global
gcloud compliance-manager cloud-control-deployments list --project=my-project-number --location=global
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--organization`: The organization id of the location resource. To set the `organization`…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
