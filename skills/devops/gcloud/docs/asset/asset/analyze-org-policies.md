# `gcloud asset`

Manage the Cloud Asset Inventory. Back to [asset](../asset.md).

### `analyze-org-policies`

Analyze organization policies under a scope.

```bash
gcloud asset analyze-org-policies --constraint --scope
gcloud asset analyze-org-policies --scope=organizations/YOUR_ORG_ID --constraint=YOUR_CONSTRAINT_NAME --limit=10
```

- `--scope`: Scope can only be an organization. The analysis is limited to the Cloud…
- `--constraint`: The name of the constraint to analyze organization policies for. The response…
- `--limit`: Maximum number of resources to list. The default is *unlimited*. This flag…

Flags: `--filter`, `--page-size`, `--sort-by`
