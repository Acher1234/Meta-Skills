# `gcloud design-center spaces application-templates`

Manage application template resources. Back to [index](index.md).

### `commit`  ⚠️ write

Commit an application template.

```bash
gcloud design-center spaces application-templates commit APPLICATION_TEMPLATE
gcloud design-center spaces application-templates commit my-app-template --space=my-space --project=my-project --location=us-central1
gcloud design-center spaces application-templates commit projects/my-project/locations/us-central1/spaces/my-space/applicationTemplates/my-app-template
```

- `--location`: The location id of the applicationTemplate resource. To set the `location`…
- `--space`: The space id of the applicationTemplate resource. To set the `space`…

### `create`  ⚠️ write

Create an application template.

```bash
gcloud design-center spaces application-templates create APPLICATION_TEMPLATE
gcloud design-center spaces application-templates create my-app-template --space=my-space --project=my-project --location=us-central1
gcloud design-center spaces application-templates create projects/my-project/locations/us-central1/spaces/my-space/applicationTemplates/my-app-template
```

- `--location`: The location id of the applicationTemplate resource. To set the `location`…
- `--space`: The space id of the applicationTemplate resource. To set the `space`…

Flags: `--application-parameters`, `--composition-type`, `--description`, `--display-name`, `--root-input-variables`, `--root-output-variables`, `--saas-runtime-context-names`

### `delete`  ⚠️ write

Delete an application template.

```bash
gcloud design-center spaces application-templates delete APPLICATION_TEMPLATE
gcloud design-center spaces application-templates delete my-app-template --space=my-space --project=my-project --location=us-central1
gcloud design-center spaces application-templates delete projects/my-project/locations/us-central1/spaces/my-space/applicationTemplates/my-app-template
```

- `--location`: The location id of the applicationTemplate resource. To set the `location`…
- `--space`: The space id of the applicationTemplate resource. To set the `space`…

Flags: `--force`

### `describe`

Describe an application template.

```bash
gcloud design-center spaces application-templates describe APPLICATION_TEMPLATE
gcloud design-center spaces application-templates describe my-app-template --space=my-space --project=my-project --location=us-central1
gcloud design-center spaces application-templates describe projects/my-project/locations/us-central1/spaces/my-space/applicationTemplates/my-app-template
```

- `--location`: The location id of the applicationTemplate resource. To set the `location`…
- `--space`: The space id of the applicationTemplate resource. To set the `space`…

### `export`

Export IaC for an application template.

```bash
gcloud design-center spaces application-templates export APPLICATION_TEMPLATE
gcloud design-center spaces application-templates export my-template --space=my-space --project=my-project --location=us-central1 --artifact-location-gcs-uri=gs://my-bucket
gcloud design-center spaces application-templates export projects/my-project/locations/us-central1/spaces/my-space/applicationTemplates/my-template --artifact-location-gcs-uri=gs://my-bucket
```

- `--location`: For resources [application_template,…
- `--space`: The space id of the applicationTemplate resource. To set the `space`…
- `--artifact-location-gcs-uri`: The Cloud Storage URI for storing the generated IaC.

Flags: `--async`, `--connection`, `--developer-connect-export-config-branch`, `--developer-connect-export-config-dir`, `--developer-connect-export-config-repo-uri`, `--export-iac-config-format`, `--tf-config-module-git-proxy-enabled`, `--tf-config-module-local-references-enabled`

### `generate`  ⚠️ write

Generate IaC for an application template.

```bash
gcloud design-center spaces application-templates generate APPLICATION_TEMPLATE
gcloud design-center spaces application-templates generate my-app-template --space=my-space --project=my-project --location=us-central1
gcloud design-center spaces application-templates generate projects/my-project/locations/us-central1/spaces/my-space/applicationTemplates/my-app-template
```

- `--location`: For resources [application_template,…
- `--space`: The space id of the applicationTemplate resource. To set the `space`…

Flags: `--artifact-location-gcs-uri`, `--connection`, `--developer-connect-export-config-branch`, `--developer-connect-export-config-dir`, `--developer-connect-export-config-repo-uri`, `--gcs-uri`, `--iac-format`

### `import`  ⚠️ write

Import to an application template.

```bash
gcloud design-center spaces application-templates import
gcloud design-center spaces application-templates import --application-template=my-app-template --space=my-space --project=my-project --location=us-central1 --shared-template-revision-uri=projects/my-project/locations/us-central1/spaces/my-space/sharedTemplates/my-shared-template/revisions/rev1
gcloud design-center spaces application-templates import --application-template=my-app-template --space=my-space --project=my-project --location=us-central1 --application-template-revision-uri=projects/my-project/locations/us-central1/spaces/my-space/applicationTemplates/another-app-template/revisions/rev2
```

- `--location`: For resources [application-template-revision-uri, application_template,…
- `--application-template`: For resources [application-template-revision-uri, application_template],…
- `--space`: For resources [application-template-revision-uri, application_template,…
- `--shared-template-revision-uri`: ID of the revision or fully qualified identifier for the revision. To set the…
- `--application-template-revision-uri`: ID of the revision or fully qualified identifier for the revision. To set the…

Flags: `--shared-template`

### `import-iac`  ⚠️ write

Import Infrastructure as Code (IaC) for an Application Template.

```bash
gcloud design-center spaces application-templates import-iac APPLICATION_TEMPLATE (--gcs-uri \| --iac-module-from-file)
gcloud design-center spaces application-templates import-iac my-template --location=us-central1 --space=dev-space --gcs-uri=gs://my-bucket/iac
gcloud design-center spaces application-templates import-iac my-template --location=us-central1 --space=dev-space --iac-module-from-file=iac_module.yaml
```

- `--gcs-uri`: The Cloud Storage URI of the Terraform code (e.g., gs://my-bucket/iac).
- `--iac-module-from-file`: Path to a local YAML or JSON file containing the IaC module definition. Use a…
- `--location`: The Cloud location for the application_template. To set the `location`…
- `--space`: The ID of the space. To set the `space` attribute: * provide the argument…

Flags: `--allow-partial-import`, `--validate-iac`

### `list`

List application templates.

```bash
gcloud design-center spaces application-templates list --space
gcloud design-center spaces application-templates list --space=my-space --project=my-project --location=us-central1
gcloud design-center spaces application-templates list --space=projects/my-project/locations/us-central1/spaces/my-space
```

- `--space`: ID of the space or fully qualified identifier for the space. To set the…
- `--location`: The location id of the space resource. To set the `location` attribute: *…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update an application template.

```bash
gcloud design-center spaces application-templates update APPLICATION_TEMPLATE
gcloud design-center spaces application-templates update my-app-template --space=my-space --project=my-project --location=us-central1 --display-name="My New App Template Name"
gcloud design-center spaces application-templates update projects/my-project/locations/us-central1/spaces/my-space/applicationTemplates/my-app-template --display-name="My New App Template Name"
```

- `--location`: The location id of the applicationTemplate resource. To set the `location`…
- `--space`: The space id of the applicationTemplate resource. To set the `space`…
- `--display-name`: Application template display name.

Flags: `--application-parameters`, `--description`, `--root-input-variables`, `--root-output-variables`, `--saas-runtime-context-names` (+13 more: `--help`)
