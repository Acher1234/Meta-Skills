# `gcloud asset`

Manage the Cloud Asset Inventory. Back to [asset](../asset.md).

### `search-all-resources`

Searches all Cloud resources within the specified accessible scope, such as a project, folder or organization.

```bash
gcloud asset search-all-resources
gcloud asset search-all-resources --scope='organizations/ORGANIZATION_ID' --query='name:xyz*'
```

- `--scope`: A scope can be a project, a folder, or an organization. The search is limited…
- `--query`: The query statement. See [how to construct a…

Flags: `--asset-types`, `--filter`, `--limit`, `--order-by`, `--page-size`, `--read-mask`, `--sort-by`
