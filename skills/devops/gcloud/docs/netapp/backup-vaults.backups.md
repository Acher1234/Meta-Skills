# `gcloud netapp backup-vaults backups`

Create and manage Cloud NetApp Backups. Back to [index](index.md).

### `create`  ⚠️ write

Create a Cloud NetApp Backup.

```bash
gcloud netapp backup-vaults backups create BACKUP (--ontap-source)
gcloud netapp backup-vaults backups create BACKUP --location=LOCATION --async --backup-vault=BACKUP_VAULT --source-volume=SOURCE_VOL
```

- `--ontap-source`: ONTAP source for the backup. It consists of the following fields: *…
- `--location`: The location of the backup. To set the `location` attribute: * provide the…
- `--async`: Return immediately, without waiting for the operation in progress to complete.
- `--backup-vault`: ID of the backup_vault or fully qualified identifier for the backup_vault. To…
- `--source-volume`: ID of the volume or fully qualified identifier for the volume. To set the…

Flags: `--description`, `--labels`, `--source-snapshot`

### `delete`  ⚠️ write

Delete a Cloud NetApp Backup.

```bash
gcloud netapp backup-vaults backups delete BACKUP
gcloud netapp backup-vaults backups delete BACKUP --location=us-central1 --backup-vault=BACKUP_VAULT
gcloud netapp backup-vaults backups delete BACKUP --location=us-central1 --backup-vault=BACKUP_VAULT --async
```

- `--location`: The location of the backup. To set the `location` attribute: * provide the…
- `--backup-vault`: ID of the backup_vault or fully qualified identifier for the backup_vault. To…
- `--async`: Return immediately, without waiting for the operation in progress to complete.

### `describe`

Describe a Cloud NetApp Backup.

```bash
gcloud netapp backup-vaults backups describe BACKUP
gcloud netapp backup-vaults backups describe NAME --location=us-central1 --backup-vault=BACKUP_VAULT
```

- `--location`: The location of the backup. To set the `location` attribute: * provide the…
- `--backup-vault`: ID of the backup_vault or fully qualified identifier for the backup_vault. To…

### `list`

List Cloud NetApp Backups.

```bash
gcloud netapp backup-vaults backups list
gcloud netapp backup-vaults backups list --location=us-central1 --backup-vault=BACKUP_VAULT
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--backup-vault`: ID of the backup_vault or fully qualified identifier for the backup_vault. To…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a Cloud NetApp Backup.

```bash
gcloud netapp backup-vaults backups update BACKUP
gcloud netapp backup-vaults backups update NAME --location=us-central1 --description="new description"
```

- `--location`: The location of the backup. To set the `location` attribute: * provide the…
- `--description`: A description of the Cloud NetApp Backup

Flags: `--async`, `--backup-vault` (+3 more: `--help`)
