# `gcloud asset`

Manage the Cloud Asset Inventory. Back to [asset](../asset.md).

### `analyze-iam-policy-longrunning`

Analyzes IAM policies that match a request asynchronously and writes the results to Google Cloud Storage or BigQuery destination.

```bash
gcloud asset analyze-iam-policy-longrunning (--gcs-output-path) (--folder \| --organization \| --project)
gcloud asset analyze-iam-policy-longrunning --organization=YOUR_ORG_ID --full-resource-name=YOUR_SERVICE_ACCOUNT_FULL_RESOURCE_NAME --permissions='iam.serviceAccounts.actAs' --gcs-output-path='gs://YOUR_BUCKET_NAME/YOUR_OBJECT_NAME'
gcloud asset analyze-iam-policy-longrunning --organization=YOUR_ORG_ID --identity='user:u1@foo.com' --gcs-output-path='gs://YOUR_BUCKET_NAME/YOUR_OBJECT_NAME'
```

- `--folder`: Folder ID on which to perform the analysis. Only policies defined at or below…
- `--project`: Project ID or number on which to perform the analysis. Only policies defined…
- `--organization`: Organization ID on which to perform the analysis. Only policies defined at or…
- `--gcs-output-path`: Google Cloud Storage URI where the results will be written. URI must start…
- `--full-resource-name`: The full resource name.

Flags: `--access-time`, `--analyze-service-account-impersonation`, `--bigquery-dataset`, `--bigquery-partition-key`, `--bigquery-table-prefix`, `--bigquery-write-disposition`, `--expand-groups`, `--expand-resources`, `--expand-roles`, `--identity`, `--output-group-edges`, `--output-resource-edges`, `--permissions`, `--roles`
