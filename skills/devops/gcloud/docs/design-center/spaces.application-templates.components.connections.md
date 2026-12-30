# `gcloud design-center spaces application-templates components connections`

Manage connection resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a connection.

```bash
gcloud design-center spaces application-templates components connections create CONNECTION --destination-component-uri
gcloud design-center spaces application-templates components connections create my-connection --component=my-component --application-template=my-app-template --space=my-space --project=my-project --location=us-central1 --destination-component-uri=other-component
gcloud design-center spaces application-templates components connections create my-connection --component=my-component --application-template=my-app-template --space=my-space --project=my-project --location=us-central1 --destination-component-uri=projects/my-project/locations/us-central1/spaces/my-space/applicationTemplates/my-app-template/components/other-component
```

- `--destination-component-uri`: ID of the component or fully qualified identifier for the component. To set…
- `--location`: For resources [connection, destination-component-uri], provides fallback value…
- `--component`: The component id of the connection resource. To set the `component` attribute:…
- `--application-template`: For resources [connection, destination-component-uri], provides fallback value…
- `--space`: For resources [connection, destination-component-uri], provides fallback value…

Flags: `--destination-component-parameters`, `--source-component-parameters`

### `delete`  ⚠️ write

Delete a connection.

```bash
gcloud design-center spaces application-templates components connections delete CONNECTION
gcloud design-center spaces application-templates components connections delete my-connection --component=my-component --application-template=my-app-template --space=my-space --project=my-project --location=us-central1
gcloud design-center spaces application-templates components connections delete projects/my-project/locations/us-central1/spaces/my-space/applicationTemplates/my-app-template/components/my-component/connections/my-connection
```

- `--location`: The location id of the connection resource. To set the `location` attribute: *…
- `--component`: The component id of the connection resource. To set the `component` attribute:…
- `--application-template`: The applicationTemplate id of the connection resource. To set the…
- `--space`: The space id of the connection resource. To set the `space` attribute: *…

### `describe`

Describe a connection.

```bash
gcloud design-center spaces application-templates components connections describe CONNECTION
gcloud design-center spaces application-templates components connections describe my-connection --component=my-component --application-template=my-app-template --space=my-space --project=my-project --location=us-central1
gcloud design-center spaces application-templates components connections describe projects/my-project/locations/us-central1/spaces/my-space/applicationTemplates/my-app-template/components/my-component/connections/my-connection
```

- `--location`: The location id of the connection resource. To set the `location` attribute: *…
- `--component`: The component id of the connection resource. To set the `component` attribute:…
- `--application-template`: The applicationTemplate id of the connection resource. To set the…
- `--space`: The space id of the connection resource. To set the `space` attribute: *…

### `list`

List connections.

```bash
gcloud design-center spaces application-templates components connections list --component
gcloud design-center spaces application-templates components connections list  --component=my-component --application-template=my-app-template --space=my-space --project=my-project --location=us-central1
gcloud design-center spaces application-templates components connections list --component=projects/my-project/locations/us-central1/spaces/my-space/applicationTemplates/my-app-template/components/my-component
```

- `--component`: ID of the component or fully qualified identifier for the component. To set…
- `--location`: The location id of the component resource. To set the `location` attribute: *…
- `--application-template`: The applicationTemplate id of the component resource. To set the…
- `--space`: The space id of the component resource. To set the `space` attribute: *…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a connection.

```bash
gcloud design-center spaces application-templates components connections update CONNECTION
gcloud design-center spaces application-templates components connections update my-connection --component=my-component --application-template=my-app-template --space=my-space --project=my-project --location=us-central1 --destination-component-uri=other-new-component
gcloud design-center spaces application-templates components connections update my-connection --component=my-component --application-template=my-app-template --space=my-space --project=my-project --location=us-central1 --destination-component-uri=projects/my-project/locations/us-central1/spaces/my-space/applicationTemplates/my-app-template/components/other-new-component
```

- `--location`: For resources [connection, destination-component-uri], provides fallback value…
- `--component`: The component id of the connection resource. To set the `component` attribute:…
- `--application-template`: For resources [connection, destination-component-uri], provides fallback value…
- `--space`: For resources [connection, destination-component-uri], provides fallback value…
- `--destination-component-uri`: ID of the component or fully qualified identifier for the component. To set…

Flags: `--destination-component-parameters`, `--source-component-parameters` (+6 more: `--help`)
