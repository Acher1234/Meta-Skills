# `gcloud asset`

Manage the Cloud Asset Inventory. Back to [asset](../asset.md).

### `search-all-iam-policies`

Searches all IAM policies within the specified accessible scope, such as a project, folder or organization.

```bash
gcloud asset search-all-iam-policies
gcloud asset search-all-iam-policies --scope='organizations/ORGANIZATION_ID' --query='policy:amy@mycompany.com'
```

- `--scope`: Scope can be a project, a folder, or an organization. The search is limited to…
- `--query`: Query statement. See [how to construct a…

Flags: `--asset-types`, `--filter`, `--limit`, `--order-by`, `--page-size`, `--sort-by`
