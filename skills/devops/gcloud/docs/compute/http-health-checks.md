# `gcloud compute http-health-checks`

Read and manipulate HTTP health checks for load balanced instances. Back to [index](index.md).

### `create`  ⚠️ write

Create a legacy HTTP health check.

```bash
gcloud compute http-health-checks create NAME
```

Flags: `--check-interval`, `--description`, `--healthy-threshold`, `--host`, `--port`, `--request-path`, `--timeout`, `--unhealthy-threshold`

### `delete`  ⚠️ write

Delete HTTP health checks.

```bash
gcloud compute http-health-checks delete NAME …
```

### `describe`

Display detailed information about an HTTP health check.

```bash
gcloud compute http-health-checks describe NAME
```

### `list`

List Google Compute Engine health checks.

```bash
gcloud compute http-health-checks list [NAME …]
gcloud compute http-health-checks list
gcloud compute http-health-checks list --uri
```

- `--uri`: Print a list of resource URIs instead of the default output, and change the…

Flags: `--filter`, `--limit`, `--page-size`, `--regexp`, `--sort-by`

### `test-iam-permissions`

Test IAM permissions for a Compute Engine HTTP health check.

```bash
gcloud compute http-health-checks test-iam-permissions HTTP_HEALTH_CHECK --permissions
gcloud compute http-health-checks test-iam-permissions my-http-health-check --permissions=compute.httpHealthChecks.list
```

- `--permissions`: Permissions to be tested.

### `update`  ⚠️ write

Update a legacy HTTP health check.

```bash
gcloud compute http-health-checks update NAME
```

Flags: `--check-interval`, `--description`, `--healthy-threshold`, `--host`, `--port`, `--request-path`, `--timeout`, `--unhealthy-threshold`
