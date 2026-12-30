# `gcloud netapp backup-vaults`

Create and manage Cloud NetApp Backup Vaults. Back to [index](index.md).

### `create`  ⚠️ write

Create a Cloud NetApp Backup Vault.

```bash
gcloud netapp backup-vaults create BACKUP_VAULT
gcloud netapp backup-vaults create BACKUP_VAULT --location=LOCATION --async --description="test"
gcloud netapp backup-vaults create CMEK_BACKUP_VAULT --location=LOCATION --kms-config=projects/PROJECT/locations/LOCATION/kmsConfigs/KMS_CONFIG
```

- `--location`: The location of the backup_vault. To set the `location` attribute: * provide…
- `--async`: Return immediately, without waiting for the operation in progress to complete.
- `--description`: A description of the Cloud NetApp Backup Vault
- `--kms-config`: ID of the kms_config or fully qualified identifier for the kms_config. To set…

Flags: `--backup-retention-policy`, `--labels`

### `delete`  ⚠️ write

Delete a Cloud NetApp Volumes Backup Vault.

```bash
gcloud netapp backup-vaults delete BACKUP_VAULT
gcloud netapp backup-vaults delete BACKUP_VAULT
gcloud netapp backup-vaults delete BACKUP_VAULT --async
```

- `--location`: The location of the backup_vault. To set the `location` attribute: * provide…
- `--async`: Return immediately, without waiting for the operation in progress to complete.

### `describe`

Show metadata for a Cloud NetApp Volumes Backup Vault.

```bash
gcloud netapp backup-vaults describe BACKUP_VAULT
gcloud netapp backup-vaults describe BACKUP_VAULT
gcloud netapp backup-vaults describe BACKUP_VAULT --location=us-central1
```

- `--location`: The location of the backup_vault. To set the `location` attribute: * provide…

### `list`

List Cloud NetApp Volumes Backup Vaults.

```bash
gcloud netapp backup-vaults list
gcloud netapp backup-vaults list
gcloud netapp backup-vaults list --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a Cloud NetApp Volumes Backup Vault.

```bash
gcloud netapp backup-vaults update BACKUP_VAULT
gcloud netapp backup-vaults update BACKUP_VAULT --location=us-central1 --description="new description" --update-labels=newkey=newval
gcloud netapp backup-vaults update BACKUP_VAULT --async --location=us-central1 --description="new description"  --update-labels=newkey=newval
```

- `--location`: The location of the backup_vault. To set the `location` attribute: * provide…
- `--description`: A description of the Cloud NetApp Backup Vault
- `--update-labels`: List of label KEY=VALUE pairs to update. If a label exists, its value is…
- `--async`: Return immediately, without waiting for the operation in progress to complete.

Flags: `--backup-retention-policy` (+2 more: `--help`)
