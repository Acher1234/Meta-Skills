# `gcloud audit-manager audit-scopes`

Command group for Audit Manager Audit Scopes. Back to [index](index.md).

### `generate`  ⚠️ write

Generate Audit Scope.

```bash
gcloud audit-manager audit-scopes generate --compliance-framework (--folder \| --organization \| --project) --location --output-file-name --report-format
gcloud audit-manager audit-scopes generate --project="123" --location="us-central1" --compliance-framework="organizations/ORGANIZATION_ID/locations/global/frameworks/builtin-nist-800-53-revision5" --report-format="odf" --output-directory="scopes/currentyear" --output-file-name="auditreport"
gcloud audit-manager audit-scopes generate --project="123" --location="us-central1" --compliance-framework="organizations/ORGANIZATION_ID/locations/global/frameworks/builtin-nist-800-53-revision5" --report-format="odf" --output-directory="scopes/currentyear" --output-file-name="auditreport" --parameter-overrides="overrides.json"
```

- `--location`: The location where the scope should be generated.
- `--folder`: Folder Id for which to generate audit scope
- `--organization`: Organization Id for which to generate audit scope
- `--project`: Project Id for which to generate audit scope
- `--compliance-framework`: Compliance Framework against which the Report must be generated. Eg:…

Flags: `--endpoint-mode`, `--output-directory`, `--output-file-name`, `--parameter-overrides`, `--report-format`
