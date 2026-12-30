# `gcloud compute health-sources`

Manage health sources. Back to [index](index.md).

### `create`  ⚠️ write

Create a health source.

```bash
gcloud compute health-sources create HEALTH_SOURCE --health-aggregation-policy --sources
gcloud compute health-sources create <HEALTH_SOURCE_NAME> --region=<REGION> --source-type=BACKEND_SERVICE --sources=my-backend-service --health-aggregation-policy=my-health-aggregation-policy
```

- `--sources`: URLs to the source resources. Must be size 1. Must be a BackendService if the…
- `--health-aggregation-policy`: Name, partial resource path, or complete API URL of the health aggregation…
- `--region`: The name of the Google Compute Engine region. To set the `region` attribute: *…
- `--source-type`: Specifies the type of the HealthSource. The only allowed value is…

Flags: `--async`, `--description`

### `delete`  ⚠️ write

Delete a health source.

```bash
gcloud compute health-sources delete HEALTH_SOURCE
gcloud compute health-sources delete <HEALTH_SOURCE_NAME> --region=<REGION>
```

- `--region`: The name of the Google Compute Engine region. To set the `region` attribute: *…

Flags: `--async`

### `describe`

Describe a health source.

```bash
gcloud compute health-sources describe HEALTH_SOURCE
gcloud compute health-sources describe <HEALTH_SOURCE_NAME> --region=<REGION>
```

- `--region`: The name of the Google Compute Engine region. To set the `region` attribute: *…

### `get-health`

Get health status of a health source.

```bash
gcloud compute health-sources get-health HEALTH_SOURCE
gcloud compute health-sources get-health HEALTH_SOURCE --region=REGION
```

- `--region`: Region of the health source to operate on. Overrides the default…

### `list`

List health sources.

```bash
gcloud compute health-sources list [NAME …]
```

Flags: `--filter`, `--limit`, `--page-size`, `--regexp`, `--regions`, `--sort-by`, `--uri`

### `test-iam-permissions`

Test IAM permissions for a health source.

```bash
gcloud compute health-sources test-iam-permissions HEALTH_SOURCE --permissions
gcloud compute health-sources test-iam-permissions my-health-source --region=us-east1 --permissions=compute.regionHealthSources.getIamPolicy
```

- `--permissions`: Permissions to be tested.
- `--region`: The name of the Google Compute Engine region. To set the `region` attribute: *…

### `update`  ⚠️ write

Update a health source.

```bash
gcloud compute health-sources update HEALTH_SOURCE
gcloud compute health-sources update <HEALTH_SOURCE_NAME> --region=<REGION> --sources=my-backend-service --health-aggregation-policy=my-health-aggregation-policy
```

- `--region`: The name of the Google Compute Engine region. To set the `region` attribute: *…
- `--sources`: URLs to the source resources. Must be size 1. Must be a BackendService if the…
- `--health-aggregation-policy`: Name, partial resource path, or fully-qualified API URL of the health…

Flags: `--async`, `--description`
