# `gcloud database-migration conversion-workspaces`

Manage Database Migration Service conversion workspaces. Back to [conversion-workspaces](../conversion-workspaces.md).

### `describe-ddls`

Describe DDLs in a Database Migration Service conversion workspace.

```bash
gcloud database-migration conversion-workspaces describe-ddls CONVERSION_WORKSPACE
gcloud database-migration conversion-workspaces describe-ddls my-conversion-workspace --region=us-central1
gcloud database-migration conversion-workspaces describe-ddls my-conversion-workspace --region=us-central1 --tree-type=SOURCE
```

- `--region`: The Cloud region for the conversion_workspace. To set the `region` attribute:…
- `--tree-type`: Tree type for database entities. _TREE_TYPE_ must be one of: *SOURCE*, *DRAFT*.

Flags: `--commit-id`, `--endpoint-mode`, `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uncommitted`, `--uri`
