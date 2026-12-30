# `gcloud database-migration conversion-workspaces`

Manage Database Migration Service conversion workspaces. Back to [conversion-workspaces](../conversion-workspaces.md).

### `seed`  ⚠️ write

Seed a Database Migration Service conversion workspace.

```bash
gcloud database-migration conversion-workspaces seed CONVERSION_WORKSPACE (--gcs-path)
gcloud database-migration conversion-workspaces seed my-conversion-workspace --region=us-central1 --source-connection-profile=cp1
gcloud database-migration conversion-workspaces seed my-conversion-workspace --region=us-central1 --source-connection-profile=cp1 --source-database-name-override=my-db
```

- `--gcs-path`: The Cloud Storage path containing the schema report files. Must be in the…
- `--region`: The Cloud region for the conversion_workspace. To set the `region` attribute:…
- `--source-connection-profile`: ID of the connection_profile or fully qualified identifier for the…
- `--source-database-name-override`: The database name to use when seeding from a connection profile. If not…

Flags: `--auto-commit`, `--destination-connection-profile`, `--endpoint-mode` (+1 more: `--help`)
