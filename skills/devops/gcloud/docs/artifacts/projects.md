# `gcloud artifacts projects`

Manage Artifact Registry project-level configurations for a specific location. Back to [index](index.md).

### `describe`

Describe project configuration.

```bash
gcloud artifacts projects describe
gcloud artifacts projects describe --location=us-west1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

### `update`  ⚠️ write

Update project configuration.

```bash
gcloud artifacts projects update
gcloud artifacts projects update --location=us-west1 --enable-platform-logs --severity=INFO
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--enable-platform-logs`: Enable platform logging for the project in this location.
- `--severity`: The minimum severity level of logs to generate. This flag is only applicable…

Flags: `--disable-platform-logs` (+1 more: `--help`)
