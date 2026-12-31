# `gcloud database-migration conversion-workspaces`

Manage Database Migration Service conversion workspaces. Back to [conversion-workspaces](../conversion-workspaces.md).

### `apply`  ⚠️ write

Apply a Database Migration Service conversion workspace.

```bash
gcloud database-migration conversion-workspaces apply CONVERSION_WORKSPACE --destination-connection-profile
gcloud database-migration conversion-workspaces apply my-conversion-workspace --region=us-central1 --destination-connection-profile=projects/1234/locations/us-central1/connectionProfiles/destination-connection-profile-name
```

- `--destination-connection-profile`: ID of the connection_profile or fully qualified identifier for the…
- `--region`: The Cloud region for the conversion_workspace. To set the `region` attribute:…

Flags: `--dry-run`, `--endpoint-mode`, `--filter` (+1 more: `--help`)
