# `gcloud design-center spaces applications`

Manage application resources. Back to [spaces.applications](../spaces.applications.md).

### `generate`  ⚠️ write

Generate IaC for an application.

```bash
gcloud design-center spaces applications generate APPLICATION
gcloud design-center spaces applications generate my-application --space=my-space --project=my-project --location=us-central1
gcloud design-center spaces applications generate projects/my-project/locations/us-central1/spaces/my-space/applications/my-application
```

- `--location`: For resources [application, developer-connect-export-config-repo-uri],…
- `--space`: The space id of the application resource. To set the `space` attribute: *…

Flags: `--artifact-location-gcs-uri`, `--connection`, `--developer-connect-export-config-branch`, `--developer-connect-export-config-dir`, `--developer-connect-export-config-repo-uri`, `--gcs-uri`, `--iac-format`
