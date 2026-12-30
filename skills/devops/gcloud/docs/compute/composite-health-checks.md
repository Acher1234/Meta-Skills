# `gcloud compute composite-health-checks`

Manage composite health checks. Back to [index](index.md).

### `create`  ⚠️ write

Create a composite health check.

```bash
gcloud compute composite-health-checks create COMPOSITE_HEALTH_CHECK --health-destination --health-sources
gcloud compute composite-health-checks create <COMPOSITE_HEALTH_CHECK_NAME> --region=<REGION> --health-sources=my-hs --health-destination=my-fr
```

- `--health-sources`: URLs to the HealthSource resources whose results are AND'ed. I.e. the…
- `--health-destination`: URL to the destination resource. Must be set. Must be a ForwardingRule. The…
- `--region`: The name of the Google Compute Engine region. To set the `region` attribute: *…

Flags: `--async`, `--description`

### `delete`  ⚠️ write

Delete a composite health check.

```bash
gcloud compute composite-health-checks delete COMPOSITE_HEALTH_CHECK
gcloud compute composite-health-checks delete <COMPOSITE_HEALTH_CHECK_NAME> --region=<REGION>
```

- `--region`: The name of the Google Compute Engine region. To set the `region` attribute: *…

Flags: `--async`

### `describe`

Describe a composite health check.

```bash
gcloud compute composite-health-checks describe COMPOSITE_HEALTH_CHECK
gcloud compute composite-health-checks describe <COMPOSITE_HEALTH_CHECK_NAME> --region=<REGION>
```

- `--region`: The name of the Google Compute Engine region. To set the `region` attribute: *…

### `get-health`

Get health status of a composite health check.

```bash
gcloud compute composite-health-checks get-health COMPOSITE_HEALTH_CHECK
gcloud compute composite-health-checks get-health COMPOSITE_HEALTH_CHECK --region=REGION
```

- `--region`: Region of the composite health check to operate on. Overrides the default…

### `list`

List composite health checks.

```bash
gcloud compute composite-health-checks list [NAME …]
```

Flags: `--filter`, `--limit`, `--page-size`, `--regexp`, `--regions`, `--sort-by`, `--uri`

### `test-iam-permissions`

Test IAM permissions for a Compute Engine composite health check.

```bash
gcloud compute composite-health-checks test-iam-permissions COMPOSITE_HEALTH_CHECK --permissions
gcloud compute composite-health-checks test-iam-permissions my-composite-health-check --region=us-central1 --permissions=compute.regionCompositeHealthChecks.get
```

- `--permissions`: Permissions to be tested.
- `--region`: The name of the Google Compute Engine region. To set the `region` attribute: *…

### `update`  ⚠️ write

Update a composite health check.

```bash
gcloud compute composite-health-checks update COMPOSITE_HEALTH_CHECK
gcloud compute composite-health-checks update <COMPOSITE_HEALTH_CHECK_NAME> --region=<REGION> --health-destination=my-new-fr
```

- `--region`: The name of the Google Compute Engine region. To set the `region` attribute: *…
- `--health-destination`: URL to the destination resource. Must be set. Must be a ForwardingRule. The…

Flags: `--async`, `--description`, `--health-sources`
