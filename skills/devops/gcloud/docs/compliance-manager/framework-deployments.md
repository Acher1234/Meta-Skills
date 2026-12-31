# `gcloud compliance-manager framework-deployments`

Manage Framework Deployment resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a framework deployment.

```bash
gcloud compliance-manager framework-deployments create FRAMEWORK_DEPLOYMENT --cloud-control-metadata --framework
gcloud compliance-manager framework-deployments create my-framework-deployment-id --organization=my-organization-id --location=global --target-resource-config-existing=folders/my-folder-id --framework='organizations/my-organization-id/locations/global/frameworks/my-framework-name' --framework-major-revision-id='1' --cloud-control-metadata='[{"cloudControlDetails": {"name": "organizations/my-organization-id/locations/global/cloudControls/my-control-1", "majorRevisionId": "1", "parameters": []}, "enforcementMode": "DETECTIVE"}]'
gcloud compliance-manager framework-deployments create my-framework-deployment-id --project=my-project-number --location=global --target-resource-config-existing=projects/my-project-number --framework='projects/my-project-number/locations/global/frameworks/my-framework-name' --framework-major-revision-id='1' --cloud-control-metadata='[{"cloudControlDetails": {"name": "projects/my-project-number/locations/global/cloudControls/my-control-1", "majorRevisionId": "1", "parameters": []}, "enforcementMode": "DETECTIVE"}]'
```

- `--framework`: ID of the framework or fully qualified identifier for the framework. To set…
- `--cloud-control-metadata`: Required, The deployment mode and parameters for each of the cloud controls in…
- `--location`: For resources [framework, framework_deployment], provides fallback value for…
- `--organization`: For resources [framework, framework_deployment], provides fallback value for…
- `--target-resource-config-existing`: The resource hierarchy node, in one of the following formats: -…

Flags: `--async`, `--description`, `--etag`, `--framework-major-revision-id`, `--target-resource-creation-config-folder-display-name`, `--target-resource-creation-config-folder-parent`, `--target-resource-creation-config-project-billing-account-id`, `--target-resource-creation-config-project-display-name`, `--target-resource-creation-config-project-parent`

### `delete`  ⚠️ write

Delete a framework deployment.

```bash
gcloud compliance-manager framework-deployments delete FRAMEWORK_DEPLOYMENT
gcloud compliance-manager framework-deployments delete my-framework-deployment-id --organization=my-organization-id --location=global
gcloud compliance-manager framework-deployments delete my-framework-deployment-id --project=my-project-number --location=global
```

- `--location`: The location id of the frameworkDeployment resource. To set the `location`…
- `--organization`: The organization id of the frameworkDeployment resource. To set the…

Flags: `--async`, `--etag`

### `describe`

Get a framework deployment.

```bash
gcloud compliance-manager framework-deployments describe FRAMEWORK_DEPLOYMENT
gcloud compliance-manager framework-deployments describe my-framework-deployment-id --organization=my-organization-id --location=global
gcloud compliance-manager framework-deployments describe my-framework-deployment-id --project=my-project-number --location=global
```

- `--location`: The location id of the frameworkDeployment resource. To set the `location`…
- `--organization`: The organization id of the frameworkDeployment resource. To set the…

### `list`

List framework deployments.

```bash
gcloud compliance-manager framework-deployments list --location
gcloud compliance-manager framework-deployments list --organization=my-organization-id --location=global
gcloud compliance-manager framework-deployments list --project=my-project-number --location=global
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--organization`: The organization id of the location resource. To set the `organization`…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a framework deployment.

```bash
gcloud compliance-manager framework-deployments update FRAMEWORK_DEPLOYMENT
gcloud compliance-manager framework-deployments update my-framework-deployment-id --organization=my-organization-id --location=global --cloud-control-metadata='[{"cloudControlDetails": {"name": "organizations/my-organization-id/locations/global/cloudControls/my-control-1", "majorRevisionId": "1", "parameters": []}, "enforcementMode": "DETECTIVE"}]'
gcloud compliance-manager framework-deployments update my-framework-deployment-id --project=my-project-number --location=global --cloud-control-metadata='[{"cloudControlDetails": {"name": "projects/my-project-number/locations/global/cloudControls/my-control-1", "majorRevisionId": "1", "parameters": []}, "enforcementMode": "DETECTIVE"}]'
```

- `--location`: For resources [framework, framework_deployment], provides fallback value for…
- `--organization`: For resources [framework, framework_deployment], provides fallback value for…
- `--cloud-control-metadata`: Set cloud_control_metadata to new value. The deployment mode and parameters…

Flags: `--async`, `--description`, `--etag`, `--framework`, `--framework-major-revision-id`, `--target-resource-config-existing`, `--target-resource-creation-config-folder-display-name`, `--target-resource-creation-config-folder-parent`, `--target-resource-creation-config-project-billing-account-id`, `--target-resource-creation-config-project-display-name`, `--target-resource-creation-config-project-parent` (+5 more: `--help`)
