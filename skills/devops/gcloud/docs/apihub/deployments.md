# `gcloud apihub deployments`

Manage Deployment resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a Deployment.

```bash
gcloud apihub deployments create DEPLOYMENT --display-name --endpoints --resource-uri
gcloud apihub deployments create --deployment=my-deployment --display-name="My Deployment" --deployment-type=apigee --project=my-project --location=us-central1
```

- `--endpoints`: The endpoints at which this deployment resource is listening for API requests.…
- `--resource-uri`: The resource URI identifies the deployment within its gateway. For Apigee…
- `--display-name`: The display name of the deployment.
- `--location`: The location id of the deployment resource. To set the `location` attribute: *…

Flags: `--attributes`, `--deployment-type-enum-values`, `--deployment-type-json-values`, `--deployment-type-string-values`, `--deployment-type-uri-values`, `--description`, `--documentation-external-uri`, `--environment-enum-values`, `--environment-json-values`, `--environment-string-values`, `--environment-uri-values`, `--management-url-enum-values`, `--management-url-json-values`, `--management-url-string-values`, `--management-url-uri-values`, `--slo-enum-values`, `--slo-json-values`, `--slo-string-values`, `--slo-uri-values`, `--source-environment` (+6 more: `--help`)

### `delete`  ⚠️ write

Delete a Deployment.

```bash
gcloud apihub deployments delete DEPLOYMENT
gcloud apihub deployments delete my-deployment --project=my-project --location=us-central1
```

- `--location`: The location id of the deployment resource. To set the `location` attribute: *…

### `describe`

Describe a Deployment.

```bash
gcloud apihub deployments describe DEPLOYMENT
gcloud apihub deployments describe my-deployment --project=my-project --location=us-central1
```

- `--location`: The location id of the deployment resource. To set the `location` attribute: *…

### `list`

List Deployments.

```bash
gcloud apihub deployments list --location
gcloud apihub deployments list --project=my-project --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update deployments.

```bash
gcloud apihub deployments update DEPLOYMENT
gcloud apihub deployments update my-deployment --display-name="New Deployment Name" --project=my-project --location=us-central1
```

- `--location`: The location id of the deployment resource. To set the `location` attribute: *…
- `--display-name`: The display name of the deployment.

Flags: `--attributes`, `--deployment-type-enum-values`, `--deployment-type-json-values`, `--deployment-type-string-values`, `--deployment-type-uri-values`, `--description`, `--documentation-external-uri`, `--endpoints`, `--environment-enum-values`, `--environment-json-values`, `--environment-string-values`, `--environment-uri-values`, `--management-url-enum-values`, `--management-url-json-values`, `--management-url-string-values`, `--management-url-uri-values`, `--resource-uri`, `--slo-enum-values`, `--slo-json-values`, `--slo-string-values` (+32 more: `--help`)
