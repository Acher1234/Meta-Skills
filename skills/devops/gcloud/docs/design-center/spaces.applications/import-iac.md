# `gcloud design-center spaces applications`

Manage application resources. Back to [spaces.applications](../spaces.applications.md).

### `import-iac`  ⚠️ write

Import Infrastructure as Code (IaC) for an Application.

```bash
gcloud design-center spaces applications import-iac APPLICATION (--gcs-uri \| --iac-module-from-file)
gcloud design-center spaces applications import-iac my-app --location=us-central1 --space=dev-space --gcs-uri=gs://my-bucket/iac
gcloud design-center spaces applications import-iac my-app --location=us-central1 --space=dev-space --iac-module-from-file=iac_module.yaml
```

- `--gcs-uri`: The Cloud Storage URI of the Terraform code (e.g., gs://my-bucket/iac).
- `--iac-module-from-file`: Path to a local YAML or JSON file containing the IaC module definition. Use a…
- `--location`: The Cloud location for the application. To set the `location` attribute: *…
- `--space`: The ID of the space. To set the `space` attribute: * provide the argument…

Flags: `--allow-partial-import`, `--validate-iac`
