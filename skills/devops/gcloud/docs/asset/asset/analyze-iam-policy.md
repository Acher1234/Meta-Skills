# `gcloud asset`

Manage the Cloud Asset Inventory. Back to [asset](../asset.md).

### `analyze-iam-policy`

Analyzes IAM policies that match a request.

```bash
gcloud asset analyze-iam-policy (--folder \| --organization \| --project)
gcloud asset analyze-iam-policy --organization=YOUR_ORG_ID --full-resource-name=YOUR_SERVICE_ACCOUNT_FULL_RESOURCE_NAME --permissions='iam.serviceAccounts.actAs'
gcloud asset analyze-iam-policy --organization=YOUR_ORG_ID --identity='user:u1@foo.com'
```

- `--folder`: Folder ID on which to perform the analysis. Only policies defined at or below…
- `--project`: Project ID or number on which to perform the analysis. Only policies defined…
- `--organization`: Organization ID on which to perform the analysis. Only policies defined at or…
- `--full-resource-name`: The full resource name.
- `--permissions`: The permissions to appear in the result.

Flags: `--access-time`, `--analyze-service-account-impersonation`, `--execution-timeout`, `--expand-groups`, `--expand-resources`, `--expand-roles`, `--identity`, `--output-group-edges`, `--output-resource-edges`, `--roles`, `--saved-analysis-query`, `--show-response`
