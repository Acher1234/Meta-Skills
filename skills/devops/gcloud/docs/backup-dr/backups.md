# `gcloud backup-dr backups`

Manage Backup and DR backups. Back to [index](index.md).

### `delete`  ⚠️ write

Delete the specified Backup.

```bash
gcloud backup-dr backups delete BACKUP
gcloud backup-dr backups delete sample-backup --backup-vault=sample-vault --data-source=sample-ds --project=sample-project --location=us-central1
```

- `--location`: The location of the Backup. To set the `location` attribute: * provide the…
- `--backup-vault`: The ID of the Backup Vault. To set the `backup-vault` attribute: * provide the…
- `--data-source`: The ID of the Data Source. To set the `data-source` attribute: * provide the…

Flags: `--async`

### `describe`

Show details of the backup.

```bash
gcloud backup-dr backups describe BACKUP
gcloud backup-dr backups describe BACKUP
```

- `--location`: Location ID of the resource. To set the `location` attribute: * provide the…

Flags: `--backup-vault`, `--data-source`

### `fetch-for-resource-type`

Fetch Backups for a given resource type and location.

```bash
gcloud backup-dr backups fetch-for-resource-type RESOURCE_TYPE --data-source
gcloud backup-dr backups fetch-for-resource-type sqladmin.googleapis.com/Instance --data-source=my-data-source --backup-vault=my-vault --location=us-central1
```

- `--data-source`: ID of the Data Source or fully qualified identifier for the Data Source. To…
- `--location`: The location of the Data Source. To set the `location` attribute: * provide…
- `--backup-vault`: The ID of the Backup Vault. To set the `backup-vault` attribute: * provide the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `list`

List Backups.

```bash
gcloud backup-dr backups list
gcloud backup-dr backups list
gcloud backup-dr backups list --data-source=my-data-source --backup-vault=my-vault --location=my-location
```

- `--location`: Location ID of the resource. To set the `location` attribute: * provide the…
- `--data-source`: ID of the dataSource or fully qualified identifier for the dataSource. To set…
- `--backup-vault`: The ID of the Backup Vault. To set the `backup-vault` attribute: * provide the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update the specified Backup.

```bash
gcloud backup-dr backups update BACKUP
gcloud backup-dr backups update sample-backup --backup-vault=sample-vault --data-source=sample-ds --project=sample-project --location=us-central1 --enforced-retention-end-time="2025-02-14T01:10:20Z"
gcloud backup-dr backups update my-backup --backup-vault=test-bv --location=us-central1 --update-labels=env=prod,team=storage
```

- `--location`: The location of the Backup. To set the `location` attribute: * provide the…
- `--backup-vault`: The ID of the Backup Vault. To set the `backup-vault` attribute: * provide the…
- `--data-source`: The ID of the Data Source. To set the `data-source` attribute: * provide the…
- `--enforced-retention-end-time`: Backups cannot be deleted until this time or later. This period can be…
- `--update-labels`: A list of labels to apply to the backup. Keys must start with a lowercase…

Flags: `--async`, `--expire-time` (+2 more: `--help`)
