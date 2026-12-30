# `gcloud backup-dr backup-vaults`

Manage Backup and DR backup vaults. Back to [index](index.md).

### `create`  ⚠️ write

Create a Backup and DR backup vault.

```bash
gcloud backup-dr backup-vaults create BACKUP_VAULT --backup-min-enforced-retention
gcloud backup-dr backup-vaults create BACKUP_VAULT --location=MY_LOCATION             --backup-min-enforced-retention="p1m1d"
gcloud backup-dr backup-vaults create BACKUP_VAULT --location=MY_LOCATION             --backup-min-enforced-retention="1d" --description=DESCRIPTION
```

- `--backup-min-enforced-retention`: Backups will be kept for this minimum period before they can be deleted. Once…
- `--location`: The location of the Backup Vault. To set the `location` attribute: * provide…
- `--description`: Optional description for the backup vault (2048 characters or less).

Flags: `--access-restriction`, `--backup-retention-inheritance`, `--effective-time`, `--kms-key`, `--labels` (+1 more: `--help`)

### `delete`  ⚠️ write

Delete the specified Backup Vault.

```bash
gcloud backup-dr backup-vaults delete BACKUP_VAULT
gcloud backup-dr backup-vaults delete BACKUP_VAULT --location=MY_LOCATION
gcloud backup-dr backup-vaults delete BACKUP_VAULT --location=MY_LOCATION --ignore-inactive-datasources
```

- `--location`: The location of the Backup Vault. To set the `location` attribute: * provide…
- `--ignore-inactive-datasources`: If set, the following restrictions against deletion of the backup vault…

Flags: `--allow-missing`, `--ignore-backup-plan-references` (+1 more: `--help`)

### `describe`

Show the metadata for a Backup and DR backup vault.

```bash
gcloud backup-dr backup-vaults describe BACKUP_VAULT
gcloud backup-dr backup-vaults describe BACKUP_VAULT
```

- `--location`: The location of the Backup Vault. To set the `location` attribute: * provide…

### `list`

List Backup and DR backup vaults.

```bash
gcloud backup-dr backup-vaults list
gcloud backup-dr backup-vaults list
gcloud backup-dr backup-vaults list --location=my-location
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a Backup and DR backup vault.

```bash
gcloud backup-dr backup-vaults update BACKUP_VAULT
gcloud backup-dr backup-vaults update BACKUP_VAULT --location=MY_LOCATION --effective-time="2024-03-22"
gcloud backup-dr backup-vaults update BACKUP_VAULT --location=MY_LOCATION             --backup-min-enforced-retention="400000s" --description="Updated backup vault"
```

- `--location`: The location of the Backup Vault. To set the `location` attribute: * provide…
- `--effective-time`: The time at which the enforced retention period becomes locked. This flag is…
- `--backup-min-enforced-retention`: Backups will be kept for this minimum period before they can be deleted. Once…
- `--description`: Optional description for the backup vault (2048 characters or less).

Flags: `--access-restriction`, `--force-update`, `--force-update-access-restriction`, `--unlock-backup-min-enforced-retention` (+1 more: `--help`)
