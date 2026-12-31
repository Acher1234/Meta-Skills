# `gcloud design-center spaces application-templates revisions`

Manage application template revision resources. Back to [index](index.md).

### `delete`  ⚠️ write

Delete an application template revision.

```bash
gcloud design-center spaces application-templates revisions delete REVISION
gcloud design-center spaces application-templates revisions delete my-revision --application-template=my-app-template --space=my-space --project=my-project --location=us-central1
gcloud design-center spaces application-templates revisions delete projects/my-project/locations/us-central1/spaces/my-space/applicationTemplates/my-app-template/revisions/my-revision
```

- `--location`: The location id of the revision resource. To set the `location` attribute: *…
- `--application-template`: The applicationTemplate id of the revision resource. To set the…
- `--space`: The space id of the revision resource. To set the `space` attribute: * provide…

### `describe`

Describe an application template revision.

```bash
gcloud design-center spaces application-templates revisions describe REVISION
gcloud design-center spaces application-templates revisions describe my-revision --application-template=my-app-template --space=my-space --project=my-project --location=us-central1
gcloud design-center spaces application-templates revisions describe projects/my-project/locations/us-central1/spaces/my-space/applicationTemplates/my-app-template/revisions/my-revision
```

- `--location`: The location id of the revision resource. To set the `location` attribute: *…
- `--application-template`: The applicationTemplate id of the revision resource. To set the…
- `--space`: The space id of the revision resource. To set the `space` attribute: * provide…

### `export`

Export IaC for an application template revision.

```bash
gcloud design-center spaces application-templates revisions export REVISION
gcloud design-center spaces application-templates revisions export my-revision --application-template=my-template --space=my-space --project=my-project --location=us-central1 --artifact-location-gcs-uri=gs://my-bucket
gcloud design-center spaces application-templates revisions export projects/my-project/locations/us-central1/spaces/my-space/applicationTemplates/my-template/revisions/my-revision --artifact-location-gcs-uri=gs://my-bucket
```

- `--location`: For resources [revision, developer-connect-export-config-repo-uri], provides…
- `--application-template`: The applicationTemplate id of the revision resource. To set the…
- `--space`: The space id of the revision resource. To set the `space` attribute: * provide…
- `--artifact-location-gcs-uri`: The Cloud Storage URI for storing the generated IaC.

Flags: `--async`, `--connection`, `--developer-connect-export-config-branch`, `--developer-connect-export-config-dir`, `--developer-connect-export-config-repo-uri`, `--export-iac-config-format`, `--tf-config-module-git-proxy-enabled`, `--tf-config-module-local-references-enabled`

### `generate`  ⚠️ write

Generate IaC for an application template revision.

```bash
gcloud design-center spaces application-templates revisions generate REVISION
gcloud design-center spaces application-templates revisions generate my-revision --application-template=my-app-template --space=my-space --project=my-project --location=us-central1
gcloud design-center spaces application-templates revisions generate projects/my-project/locations/us-central1/spaces/my-space/applicationTemplates/my-app-template/revisions/my-revision
```

- `--location`: For resources [revision, developer-connect-export-config-repo-uri], provides…
- `--application-template`: The applicationTemplate id of the revision resource. To set the…
- `--space`: The space id of the revision resource. To set the `space` attribute: * provide…

Flags: `--artifact-location-gcs-uri`, `--connection`, `--developer-connect-export-config-branch`, `--developer-connect-export-config-dir`, `--developer-connect-export-config-repo-uri`, `--iac-format`

### `list`

List application template revisions.

```bash
gcloud design-center spaces application-templates revisions list --application-template
gcloud design-center spaces application-templates revisions list --application-template=my-app-template --space=my-space --project=my-project --location=us-central1
gcloud design-center spaces application-templates revisions list --application-template=projects/my-project/locations/us-central1/spaces/my-space/applicationTemplates/my-app-template
```

- `--application-template`: ID of the applicationTemplate or fully qualified identifier for the…
- `--location`: The location id of the applicationTemplate resource. To set the `location`…
- `--space`: The space id of the applicationTemplate resource. To set the `space`…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
