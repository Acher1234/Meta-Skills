# `gcloud database-migration conversion-workspaces`

Manage Database Migration Service conversion workspaces. Back to [conversion-workspaces](../conversion-workspaces.md).

### `create`  ⚠️ write

Create a Database Migration Service conversion workspace.

```bash
gcloud database-migration conversion-workspaces create CONVERSION_WORKSPACE --destination-database-engine --source-database-engine
gcloud database-migration conversion-workspaces create my-conversion-workspace --region=us-central1 --display-name=cw1 --source-database-engine=ORACLE --source-database-version=11 --destination-database-engine=POSTGRESQL --destination-database-version=15
```

- `--source-database-engine`: Source database engine type. _SOURCE_DATABASE_ENGINE_ must be one of:…
- `--destination-database-engine`: Destination database engine type. _DESTINATION_DATABASE_ENGINE_ must be (only…
- `--region`: The Cloud region for the conversion_workspace. To set the `region` attribute:…
- `--display-name`: A user-friendly name for the conversion workspace. The display name can…
- `--source-database-version`: Version number for the database engine. The version number must contain…

Flags: `--ai-processing-location`, `--auto-conversion`, `--conversion-assistance`, `--destination-database-provider`, `--destination-database-version`, `--endpoint-mode`, `--global-settings`, `--pattern-matching`, `--quality-assessment`, `--source-database-provider` (+1 more: `--help`)
