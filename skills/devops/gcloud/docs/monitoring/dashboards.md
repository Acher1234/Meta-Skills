# `gcloud monitoring dashboards`

Manage Cloud Monitoring dashboards. Back to [index](index.md).

### `create`  ⚠️ write

Create a new Cloud Monitoring dashboard.

```bash
gcloud monitoring dashboards create (--config \| --config-from-file)
gcloud monitoring dashboards create --config=''' displayName: New Dashboard gridLayout: widgets: - text: content: Hello World '''
gcloud monitoring dashboards create --validate-only --config=''' displayName: New Dashboard gridLayout: widgets: - text: content: Hello World '''
```

- `--config-from-file`: Path to a JSON or YAML file containing the dashboard configuration. Use a full…
- `--config`: Dashboard configuration, in either JSON or YAML format, as a string.
- `--validate-only`: When set, validate the dashboard but do not save it.

### `delete`  ⚠️ write

Delete a Cloud Monitoring dashboard.

```bash
gcloud monitoring dashboards delete DASHBOARD
gcloud monitoring dashboards delete MY-DASHBOARD
gcloud monitoring dashboards delete MY-DASHBOARD --project=MY-PROJECT
```

### `describe`

Describe a Cloud Monitoring dashboard.

```bash
gcloud monitoring dashboards describe DASHBOARD
gcloud monitoring dashboards describe MY-DASHBOARD
gcloud monitoring dashboards describe MY-DASHBOARD --format=json
```

### `list`

List Cloud Monitoring dashboards.

```bash
gcloud monitoring dashboards list
gcloud monitoring dashboards list
gcloud monitoring dashboards list --project=MY-PROJECT
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a Cloud Monitoring dashboard.

```bash
gcloud monitoring dashboards update DASHBOARD (--config \| --config-from-file)
gcloud monitoring dashboards update MY-DASHBOARD --config=''' displayName: New Dashboard with New Display Name etag: KEY_FINGERPRINT gridLayout: widgets: - text: content: Hello World '''
gcloud monitoring dashboards update MY-DASHBOARD --config=''' { "displayName": "New Dashboard with New Display Name", "etag": "KEY_FINGERPRINT", "gridLayout": { "widgets": [ { "text": { "content": "Hello World", } } ] }, } '''
```

- `--config-from-file`: Path to a JSON or YAML file containing the dashboard configuration. Use a full…
- `--config`: Dashboard configuration, in either JSON or YAML format, as a string.
