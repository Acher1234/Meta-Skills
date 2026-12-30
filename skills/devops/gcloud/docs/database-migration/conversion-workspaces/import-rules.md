# `gcloud database-migration conversion-workspaces`

Manage Database Migration Service conversion workspaces. Back to [conversion-workspaces](../conversion-workspaces.md).

### `import-rules`  ⚠️ write

Import mapping rules in a Database Migration Service conversion workspace.

```bash
gcloud database-migration conversion-workspaces import-rules CONVERSION_WORKSPACE --config-files
gcloud database-migration conversion-workspaces import-rules my-conversion-workspace --region=us-central1 --file-format=ORA2PG --config-files=PATH1/config1.conf,PATH2/config2.conf
```

- `--config-files`: A list of files to import rules from. Either provide a single file path or if…
- `--region`: The Cloud region for the conversion_workspace. To set the `region` attribute:…
- `--file-format`: File format type to import rules from. _FILE_FORMAT_ must be (only one value…

Flags: `--auto-commit`, `--endpoint-mode`
