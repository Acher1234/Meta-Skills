# `gcloud compute health-checks`

Read and manipulate health checks for load balanced instances. Back to [index](index.md).

### `delete`  ⚠️ write

Delete health checks.

```bash
gcloud compute health-checks delete NAME …
```

- `--region`: Region of the health checks to delete. If not specified, you might be prompted…

Flags: `--global`

### `describe`

Display detailed information about a health check.

```bash
gcloud compute health-checks describe NAME
```

- `--region`: Region of the health check to describe. If not specified, you might be…

Flags: `--global`

### `list`

List Google Compute Engine health checks.

```bash
gcloud compute health-checks list [NAME …]
gcloud compute health-checks list
gcloud compute health-checks list --uri
```

- `--uri`: Print a list of resource URIs instead of the default output, and change the…

Flags: `--filter`, `--global`, `--limit`, `--page-size`, `--protocol`, `--regexp`, `--regions`, `--sort-by`

### `test-iam-permissions`

Test IAM permissions for a Compute Engine health check.

```bash
gcloud compute health-checks test-iam-permissions NAME --permissions
gcloud compute health-checks test-iam-permissions my-health-check --permissions=compute.healthChecks.getIamPolicy
```

- `--permissions`: The set of permissions to check for the resource.
- `--region`: Region of the health check to test IAM permissions for. If not specified, you…

Flags: `--global`
