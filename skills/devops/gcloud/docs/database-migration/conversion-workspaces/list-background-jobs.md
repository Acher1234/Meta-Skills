# `gcloud database-migration conversion-workspaces`

Manage Database Migration Service conversion workspaces. Back to [conversion-workspaces](../conversion-workspaces.md).

### `list-background-jobs`

List background jobs in the conversion workspaces.

```bash
gcloud database-migration conversion-workspaces list-background-jobs CONVERSION_WORKSPACE
gcloud database-migration conversion-workspaces list-background-jobs my-conversion-workspace --region=us-central1
```

- `--region`: The name of the region. To set the `region` attribute: * provide the argument…

Flags: `--endpoint-mode`, `--max-size`, `--most-recent-per-job-type`
