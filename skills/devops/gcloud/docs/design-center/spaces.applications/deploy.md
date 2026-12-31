# `gcloud design-center spaces applications`

Manage application resources. Back to [spaces.applications](../spaces.applications.md).

### `deploy`  ⚠️ write

Deploy an application.

```bash
gcloud design-center spaces applications deploy APPLICATION
gcloud design-center spaces applications deploy my-application --space=my-space --project=my-project --location=us-central1
gcloud design-center spaces applications deploy projects/my-project/locations/us-central1/spaces/my-space/applications/my-application
```

- `--location`: The Cloud location for the application. To set the `location` attribute: *…
- `--space`: The ID of the space. To set the `space` attribute: * provide the argument…

Flags: `--async`, `--create-sa`, `--replace`, `--service-account`, `--worker-pool`
