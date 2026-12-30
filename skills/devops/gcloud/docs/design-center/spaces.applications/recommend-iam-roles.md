# `gcloud design-center spaces applications`

Manage application resources. Back to [spaces.applications](../spaces.applications.md).

### `recommend-iam-roles`  ⚠️ write

Get recommended IAM roles for a Design Center application.

```bash
gcloud design-center spaces applications recommend-iam-roles APPLICATION
gcloud design-center spaces applications recommend-iam-roles my-application --space=my-space --project=my-project --location=us-central1
gcloud design-center spaces applications recommend-iam-roles projects/my-project/locations/us-central1/spaces/my-space/applications/my-application
```

- `--location`: The Cloud location for the application. To set the `location` attribute: *…
- `--space`: The ID of the space. To set the `space` attribute: * provide the argument…

Flags: `--async`
