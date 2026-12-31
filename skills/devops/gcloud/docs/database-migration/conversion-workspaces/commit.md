# `gcloud database-migration conversion-workspaces`

Manage Database Migration Service conversion workspaces. Back to [conversion-workspaces](../conversion-workspaces.md).

### `commit`  ⚠️ write

Commit a Database Migration Service conversion workspace.

```bash
gcloud database-migration conversion-workspaces commit CONVERSION_WORKSPACE
gcloud database-migration conversion-workspaces commit my-conversion-workspace --region=us-central1 --commit-name=my-commit
```

- `--region`: The Cloud region for the conversion_workspace. To set the `region` attribute:…
- `--commit-name`: A user-friendly name for the conversion workspace commit. The commit name can…

Flags: `--endpoint-mode` (+1 more: `--help`)
