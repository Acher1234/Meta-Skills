# `gcloud sql backups`

Provide commands for working with backups of Cloud SQL instances. Back to [index](index.md).

### `create`  ⚠️ write

Creates a backup of a Cloud SQL instance.

```bash
gcloud sql backups create --instance
```

- `--instance`: Cloud SQL instance ID.
- `--location`: Choose where to store your backup. Backups are stored in the closest…

Flags: `--async`, `--description`

### `delete`  ⚠️ write

Delete a backup of a Cloud SQL instance.

```bash
gcloud sql backups delete ID
```

Flags: `--async`, `--instance`

### `describe`

Retrieves information about a backup.

```bash
gcloud sql backups describe ID
```

Flags: `--instance`

### `list`

Lists all backups associated with the project or a given instance.

```bash
gcloud sql backups list
```

Flags: `--filter`, `--instance`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `patch`  ⚠️ write

Update the Final backup of a Cloud SQL project.

```bash
gcloud sql backups patch NAME
```

Flags: `--backup-description`, `--expiry-time`, `--ttl-days`

### `restore`  ⚠️ write

Restores a backup of a Cloud SQL instance.

```bash
gcloud sql backups restore ID --restore-instance
```

- `--restore-instance`: The ID of the target Cloud SQL instance that the backup is restored to.
- `--region`: Regional location (e.g. asia-east1, us-east1). See the full list of regions at…
- `--zone`: Preferred Compute Engine zone (e.g. us-central1-a, us-central1-b, etc.).

Flags: `--activation-policy`, `--active-directory-dns-servers`, `--active-directory-domain`, `--active-directory-mode`, `--active-directory-organizational-unit`, `--active-directory-secret-manager-key`, `--allowed-psc-projects`, `--assign-ip`, `--async`, `--audit-bucket-path`, `--audit-retention-interval`, `--audit-upload-interval`, `--authorized-networks`, `--availability-type`, `--backup`, `--backup-instance`, `--backup-location`, `--backup-project`, `--backup-start-time`, `--collation` (+47 more: `--help`)
