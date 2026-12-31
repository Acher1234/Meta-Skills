# `gcloud compute https-health-checks`

Read and manipulate HTTPS health checks for load balanced instances. Back to [index](index.md).

### `create`  ⚠️ write

Create a legacy HTTPS health check.

```bash
gcloud compute https-health-checks create NAME
```

Flags: `--check-interval`, `--description`, `--healthy-threshold`, `--host`, `--port`, `--request-path`, `--timeout`, `--unhealthy-threshold`

### `delete`  ⚠️ write

Delete HTTPS health checks.

```bash
gcloud compute https-health-checks delete NAME …
```

### `describe`

Display detailed information about an HTTPS health check.

```bash
gcloud compute https-health-checks describe NAME
```

### `list`

List Google Compute Engine HTTPS health checks.

```bash
gcloud compute https-health-checks list [NAME …]
gcloud compute https-health-checks list
gcloud compute https-health-checks list --uri
```

- `--uri`: Print a list of resource URIs instead of the default output, and change the…

Flags: `--filter`, `--limit`, `--page-size`, `--regexp`, `--sort-by`

### `update`  ⚠️ write

Update a legacy HTTPS health check.

```bash
gcloud compute https-health-checks update NAME
```

Flags: `--check-interval`, `--description`, `--healthy-threshold`, `--host`, `--port`, `--request-path`, `--timeout`, `--unhealthy-threshold`
