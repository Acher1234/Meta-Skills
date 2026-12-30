# `gcloud design-center spaces application-templates components`

Manage component resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a component.

```bash
gcloud design-center spaces application-templates components create COMPONENT --shared-template-revision-uri
gcloud design-center spaces application-templates components create my-component --application-template=my-app-template --space=my-space --project=my-project --location=us-central1 --shared-template-revision-uri=projects/my-project/locations/us-central1/spaces/my-space/sharedTemplates/my-shared-template/revisions/rev1
gcloud design-center spaces application-templates components create projects/my-project/locations/us-central1/spaces/my-space/applicationTemplates/my-app-template/components/my-component --shared-template-revision-uri=projects/my-project/locations/us-central1/spaces/my-space/sharedTemplates/my-shared-template/revisions/rev1
```

- `--shared-template-revision-uri`: The shared template used to generate the component.
- `--location`: The location id of the component resource. To set the `location` attribute: *…
- `--application-template`: The applicationTemplate id of the component resource. To set the…
- `--space`: The space id of the component resource. To set the `space` attribute: *…

Flags: `--application-info-apphub-id`, `--application-info-deployment-region`, `--application-info-display-name`, `--attributes-business-owners`, `--attributes-developer-owners`, `--attributes-operator-owners`, `--criticality-level`, `--criticality-mission-critical`, `--criticality-type`, `--display-name`, `--environment`, `--environment-type`, `--input-variable-aliases`, `--parameters`, `--scope-type`, `--use-as-root-module`

### `delete`  ⚠️ write

Delete a component.

```bash
gcloud design-center spaces application-templates components delete COMPONENT
gcloud design-center spaces application-templates components delete my-component --application-template=my-app-template --space=my-space --project=my-project --location=us-central1
gcloud design-center spaces application-templates components delete projects/my-project/locations/us-central1/spaces/my-space/applicationTemplates/my-app-template/components/my-component
```

- `--location`: The location id of the component resource. To set the `location` attribute: *…
- `--application-template`: The applicationTemplate id of the component resource. To set the…
- `--space`: The space id of the component resource. To set the `space` attribute: *…

Flags: `--force`

### `describe`

Describe a component.

```bash
gcloud design-center spaces application-templates components describe COMPONENT
gcloud design-center spaces application-templates components describe my-component --application-template=my-app-template --space=my-space --project=my-project --location=us-central1
gcloud design-center spaces application-templates components describe projects/my-project/locations/us-central1/spaces/my-space/applicationTemplates/my-app-template/components/my-component
```

- `--location`: The location id of the component resource. To set the `location` attribute: *…
- `--application-template`: The applicationTemplate id of the component resource. To set the…
- `--space`: The space id of the component resource. To set the `space` attribute: *…

### `list`

List components.

```bash
gcloud design-center spaces application-templates components list --application-template
gcloud design-center spaces application-templates components list --application-template=my-app-template --space=my-space --project=my-project --location=us-central1
gcloud design-center spaces application-templates components list --application-template=projects/my-project/locations/us-central1/spaces/my-space/applicationTemplates/my-app-template
```

- `--application-template`: ID of the applicationTemplate or fully qualified identifier for the…
- `--location`: The location id of the applicationTemplate resource. To set the `location`…
- `--space`: The space id of the applicationTemplate resource. To set the `space`…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a component.

```bash
gcloud design-center spaces application-templates components update COMPONENT
gcloud design-center spaces application-templates components update my-component --application-template=my-app-template --space=my-space --project=my-project --location=us-central1 --display-name="My New Component Name"
gcloud design-center spaces application-templates components update projects/my-project/locations/us-central1/spaces/my-space/applicationTemplates/my-app-template/components/my-component --display-name="My New Component Name"
```

- `--location`: The location id of the component resource. To set the `location` attribute: *…
- `--application-template`: The applicationTemplate id of the component resource. To set the…
- `--space`: The space id of the component resource. To set the `space` attribute: *…
- `--display-name`: The component display name.

Flags: `--application-info-apphub-id`, `--application-info-deployment-region`, `--application-info-display-name`, `--attributes-business-owners`, `--attributes-developer-owners`, `--attributes-operator-owners`, `--criticality-level`, `--criticality-mission-critical`, `--criticality-type`, `--environment`, `--environment-type`, `--input-variable-aliases`, `--parameters`, `--scope-type`, `--use-as-root-module` (+16 more: `--help`)
