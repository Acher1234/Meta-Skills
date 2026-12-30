# `gcloud backup-dr resource-backup-config`

Show protection summary for resources in a particular location and project. Back to [index](index.md).

### `list`

Show backup configuration metadata associated with specified resources in a particular location for the project.

```bash
gcloud backup-dr resource-backup-config list --location
gcloud backup-dr resource-backup-config list --project=sample-project --location=us-central1 --filter="target_resource_display_name=resource-1"
gcloud backup-dr resource-backup-config list --project=sample-project --location=us-central1 --filter="target_resource_display_name=resource-1 AND backup_configured=true"
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--filter`: Apply a Boolean filter _EXPRESSION_ to each resource item to be listed. If the…

Flags: `--limit`, `--page-size`, `--sort-by`, `--uri`
