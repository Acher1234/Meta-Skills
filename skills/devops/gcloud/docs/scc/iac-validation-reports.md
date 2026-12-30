# `gcloud scc iac-validation-reports`

Manage Cloud SCC (Security Command Center) iac-validation-reports. Back to [index](index.md).

### `create`  ⚠️ write

Create a Cloud Security Command Center (SCC) IaC Validation Report.

```bash
gcloud scc iac-validation-reports create PARENT --tf-plan-file
gcloud scc iac-validation-reports create organizations/ORGANIZATION_ID/locations/global --tf-plan-file=planFile.json
```

- `--tf-plan-file`: Path to a JSON file containing the IaC plan to be validated. Use a full or…

Flags: `--async`

### `describe`

Describe a Cloud Security Command Center (SCC) IaC Validation Report.

```bash
gcloud scc iac-validation-reports describe REPORT
gcloud scc iac-validation-reports describe organizations/ORGANIZATION_ID/locations/global/reports/abcef-gh
gcloud scc iac-validation-reports describe abcef-gh --organization=123 --location=global
```

- `--location`: ID of the location where the resource exists (for example, global). To set the…
- `--organization`: ID of the organization which is the parent of the resource. To set the…

### `list`

Lists all the Cloud Security Command Center (SCC) IaC validation reports for an organization.

```bash
gcloud scc iac-validation-reports list [PARENT]
gcloud scc iac-validation-reports list organizations/ORGANIZATION_ID/locations/global/reports
gcloud scc iac-validation-reports list --organization=123 --location=global
```

- `--location`: When data residency controls are enabled, this attribute specifies the…
- `--organization`: The organization ID (e.g., 123) that contains the resource.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`
