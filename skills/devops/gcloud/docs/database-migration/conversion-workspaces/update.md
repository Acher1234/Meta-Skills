# `gcloud database-migration conversion-workspaces`

Manage Database Migration Service conversion workspaces. Back to [conversion-workspaces](../conversion-workspaces.md).

### `update`  ⚠️ write

Update a Database Migration Service conversion workspace.

```bash
gcloud database-migration conversion-workspaces update CONVERSION_WORKSPACE
gcloud database-migration conversion-workspaces update my-conversion-workspace --region=us-central1 --display-name=new-display-name
```

- `--region`: The Cloud region for the conversion_workspace. To set the `region` attribute:…
- `--display-name`: A user-friendly name for the conversion workspace. The display name can…

Flags: `--ai-processing-location`, `--auto-conversion`, `--conversion-assistance`, `--endpoint-mode`, `--global-filter`, `--pattern-matching`, `--quality-assessment`, `--source-database-name-override` (+1 more: `--help`)
