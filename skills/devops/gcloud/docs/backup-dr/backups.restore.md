# `gcloud backup-dr backups restore`

Manage restore operations for resources. Back to [index](index.md).

### `compute`  ⚠️ write

Restores a Compute Engine VM Backup.

```bash
gcloud backup-dr backups restore compute BACKUP --name --target-project --target-zone
gcloud backup-dr backups restore compute sample-backup --project=sample-project --location=us-central1 --backup-vault=sample-backup-vault --data-source=sample-data-source --<target-properties>
```

- `--name`: Name of the restored Compute Instance.
- `--target-project`: Project where the restore should happen.
- `--target-zone`: Zone where the target instance is restored.
- `--location`: The location of the Backup. To set the `location` attribute: * provide the…
- `--backup-vault`: The ID of the Backup Vault. To set the `backup-vault` attribute: * provide the…

Flags: `--accelerator`, `--async`, `--can-ip-forward`, `--confidential-compute`, `--create-disk`, `--data-source`, `--deletion-protection`, `--description`, `--enable-display-device`, `--enable-uefi-networking`, `--hostname`, `--instance-kms-key`, `--instance-termination-action`, `--key-revocation-action-type`, `--labels`, `--local-ssd-recovery-timeout`, `--machine-type`, `--maintenance-policy`, `--metadata`, `--min-cpu-platform` (+19 more: `--help`)

### `disk`  ⚠️ write

Restores a Compute Disk Backup.

```bash
gcloud backup-dr backups restore disk BACKUP --name --target-project
gcloud backup-dr backups restore disk sample-backup --project=sample-project --location=us-central1 --backup-vault=sample-backup-vault --data-source=sample-data-source --<target-properties>
```

- `--name`: Name of the restored Disk.
- `--target-project`: Project where the restore should happen.
- `--location`: The location of the Backup. To set the `location` attribute: * provide the…
- `--backup-vault`: The ID of the Backup Vault. To set the `backup-vault` attribute: * provide the…
- `--data-source`: The ID of the Data Source. To set the `data-source` attribute: * provide the…

Flags: `--access-mode`, `--architecture`, `--async`, `--confidential-compute`, `--description`, `--guest-os-features`, `--kms-key`, `--labels`, `--licenses`, `--provisioned-iops`, `--provisioned-throughput`, `--replica-zones`, `--resource-policies`, `--size`, `--source-instance-boot-disk`, `--source-instance-disk-device-name`, `--storage-pool`, `--target-region`, `--target-zone`, `--type` (+2 more: `--help`)
