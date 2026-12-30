# `gcloud design-center spaces applications`

Manage application resources. Back to [spaces.applications](../spaces.applications.md).

### `update`  ⚠️ write

Update an application.

```bash
gcloud design-center spaces applications update APPLICATION
gcloud design-center spaces applications update my-application --space=my-space --project=my-project --location=us-central1 --display-name="My New Application Name"
gcloud design-center spaces applications update projects/my-project/locations/us-central1/spaces/my-space/applications/my-application --display-name="My New Application Name"
```

- `--location`: The location id of the application resource. To set the `location` attribute:…
- `--space`: The space id of the application resource. To set the `space` attribute: *…
- `--display-name`: Display name of the application.

Flags: `--app-parameters`, `--attributes-business-owners`, `--attributes-developer-owners`, `--attributes-operator-owners`, `--component-parameters`, `--composite-application-parameters-service-account-map`, `--connection-configs`, `--criticality-level`, `--criticality-mission-critical`, `--criticality-type`, `--deployment-project`, `--deployment-region`, `--description`, `--environment`, `--environment-type`, `--gke-deployment-target-cluster-self-link`, `--gke-deployment-target-kubernetes-service-account`, `--gke-deployment-target-kubernetes-service-account-creation`, `--gke-deployment-target-namespace`, `--import-existing-resources` (+32 more: `--help`)
