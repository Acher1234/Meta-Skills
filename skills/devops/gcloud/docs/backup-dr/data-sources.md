# `gcloud backup-dr data-sources`

View Backup and DR data sources. Back to [index](index.md).

### `describe`

Show details of the data source.

```bash
gcloud backup-dr data-sources describe DATA_SOURCE
gcloud backup-dr data-sources describe DATA_SOURCE
```

- `--location`: Location ID of the resource. To set the `location` attribute: * provide the…

Flags: `--backup-vault`

### `list`

List Data Sources.

```bash
gcloud backup-dr data-sources list
gcloud backup-dr data-sources list
gcloud backup-dr data-sources list --backup-vault=my-vault --location=my-location
```

- `--location`: Location ID of the resource. To set the `location` attribute: * provide the…
- `--backup-vault`: ID of the backup_vault or fully qualified identifier for the backup_vault. To…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
