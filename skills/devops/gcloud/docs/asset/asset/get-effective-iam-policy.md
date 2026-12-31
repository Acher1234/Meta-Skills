# `gcloud asset`

Manage the Cloud Asset Inventory. Back to [asset](../asset.md).

### `get-effective-iam-policy`

Get effective IAM policies for a specified list of resources within accessible scope, such as a project, folder or organization.

```bash
gcloud asset get-effective-iam-policy --names --scope
gcloud asset get-effective-iam-policy --scope=organizations/YOUR_ORG_ID --names=RESOURCE_NAME1
gcloud asset get-effective-iam-policy --scope=folders/YOUR_FOLDER_ID --names=RESOURCE_NAME1,RESOURCE_NAME2
```

- `--scope`: Scope can be a project, a folder, or an organization. The search is limited to…
- `--names`: Names refer to a list of [full resource…
