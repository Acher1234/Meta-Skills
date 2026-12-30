# `gcloud design-center spaces applications`

Manage application resources. Back to [spaces.applications](../spaces.applications.md).

### `create`  ⚠️ write

Create an application.

```bash
gcloud design-center spaces applications create APPLICATION --scope-type
gcloud design-center spaces applications create my-application --space=my-space --project=my-project --location=us-central1 --display-name="My Application" --description="My application description" --scope-type=global --source-application-template-revision=projects/my-project/locations/us-central1/spaces/my-space/applicationTemplates/my-app-template/revisions/rev1
gcloud design-center spaces applications create my-application --space=my-space --project=my-project --location=us-central1 --deployment-project=my-deployment-project --deployment-region=us-east1 --scope-type=regional --source-application-template-revision=projects/my-project/locations/us-central1/spaces/my-space/applicationTemplates/my-app-template/revisions/rev1
```

- `--scope-type`: Scope Type. _SCOPE_TYPE_ must be one of: *global*::: Global type.…
- `--location`: The location id of the application resource. To set the `location` attribute:…
- `--space`: The space id of the application resource. To set the `space` attribute: *…
- `--display-name`: Display name of the application.
- `--description`: Description of the application.

Flags: `--app-parameters`, `--attributes-business-owners`, `--attributes-developer-owners`, `--attributes-operator-owners`, `--component-parameters`, `--composite-application-parameters-service-account-map`, `--connection-configs`, `--criticality-level`, `--criticality-mission-critical`, `--criticality-type`, `--deployment-project`, `--deployment-region`, `--environment`, `--environment-type`, `--gke-deployment-target-cluster-self-link`, `--gke-deployment-target-kubernetes-service-account`, `--gke-deployment-target-kubernetes-service-account-creation`, `--gke-deployment-target-namespace`, `--import-existing-resources`, `--params-update-strategy` (+4 more: `--help`)
