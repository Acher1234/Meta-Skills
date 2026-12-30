# `gcloud design-center spaces applications`

Manage application resources. Back to [spaces.applications](../spaces.applications.md).

### `delete`  ⚠️ write

Delete an application.

```bash
gcloud design-center spaces applications delete APPLICATION
gcloud design-center spaces applications delete my-application --space=my-space --project=my-project --location=us-central1
gcloud design-center spaces applications delete projects/my-project/locations/us-central1/spaces/my-space/applications/my-application
```

- `--location`: The location id of the application resource. To set the `location` attribute:…
- `--space`: The space id of the application resource. To set the `space` attribute: *…

Flags: `--async`, `--force`
