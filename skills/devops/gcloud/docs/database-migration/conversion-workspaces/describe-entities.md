# `gcloud database-migration conversion-workspaces`

Manage Database Migration Service conversion workspaces. Back to [conversion-workspaces](../conversion-workspaces.md).

### `describe-entities`

Describe database entities in a Database Migration conversion workspace.

```bash
gcloud database-migration conversion-workspaces describe-entities CONVERSION_WORKSPACE --tree-type
gcloud database-migration conversion-workspaces describe-entities my-conversion-workspace --region=us-central1 --tree-type=SOURCE
```

- `--tree-type`: Tree type for database entities. _TREE_TYPE_ must be one of: *SOURCE*, *DRAFT*.
- `--region`: The Cloud region for the conversion_workspace. To set the `region` attribute:…

Flags: `--commit-id`, `--endpoint-mode`, `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uncommitted`, `--uri`
