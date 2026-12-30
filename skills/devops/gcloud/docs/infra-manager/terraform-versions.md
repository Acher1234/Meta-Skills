# `gcloud infra-manager terraform-versions`

Manage Terraform version resources. Back to [index](index.md).

### `describe`

Describe Terraform versions.

```bash
gcloud infra-manager terraform-versions describe TERRAFORM_VERSION
gcloud infra-manager terraform-versions describe projects/p1/locations/us-central1/terraformVersions/1.5.7
```

- `--location`: locations TBD To set the `location` attribute: * provide the argument…

### `list`

List Terraform versions.

```bash
gcloud infra-manager terraform-versions list
gcloud infra-manager terraform-versions list --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
