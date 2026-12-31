# `gcloud audit-manager audit-reports`

Command group for Audit Manager Audit Reports. Back to [index](index.md).

### `generate`  ⚠️ write

Generate Audit Report.

```bash
gcloud audit-manager audit-reports generate --compliance-framework (--folder \| --organization \| --project) (--gcs-uri) --location --report-format
gcloud audit-manager audit-reports generate --project=123 --location=us-central1 --compliance-framework=organizations/ORGANIZATION_ID/locations/global/frameworks/builtin-nist-800-53-revision5 --report-format=odf --gcs-uri=gs://testbucketauditmanager
gcloud audit-manager audit-reports generate --project=123 --location=us-central1 --compliance-framework=organizations/ORGANIZATION_ID/locations/global/frameworks/builtin-nist-800-53-revision5 --report-format=odf --report-export-formats=pdf --gcs-uri=gs://testbucketauditmanager
```

- `--location`: The location where the report should be generated.
- `--folder`: Folder Id for which to generate audit report
- `--organization`: Organization Id for which to generate audit report
- `--project`: Project Id for which to generate audit report
- `--compliance-framework`: Compliance Framework against which the Report must be generated. Eg:…

Flags: `--endpoint-mode`, `--gcs-uri`, `--parameter-overrides`, `--report-export-formats`, `--report-format`
