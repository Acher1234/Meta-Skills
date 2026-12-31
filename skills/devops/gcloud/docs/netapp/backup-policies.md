# `gcloud netapp backup-policies`

Create and manage Cloud NetApp Backup Policies. Back to [index](index.md).

### `create`  ⚠️ write

Create a Cloud NetApp Backup Policy.

```bash
gcloud netapp backup-policies create BACKUP_POLICY
gcloud netapp backup-policies create BACKUP_POLICY --location=us-central1 --enabled=true --daily-backup-limit=3 --weekly-backup-limit=5 --monthly-backup-limit=2 --description="first backup policy" --labels=key1=val1
```

- `--location`: The location of the backup_policy. To set the `location` attribute: * provide…
- `--enabled`: The Boolean value indiciating whether backups are made automatically according…
- `--daily-backup-limit`: Maximum number of daily backups to keep. Note that the minimum daily backup…
- `--weekly-backup-limit`: Number of weekly backups to keep. Note that the sum of daily, weekly and…
- `--monthly-backup-limit`: Number of monthly backups to keep. Note that the sum of daily, weekly and…

Flags: `--async`, `--description`, `--labels`

### `delete`  ⚠️ write

Delete a Cloud NetApp Volumes Backup Policy.

```bash
gcloud netapp backup-policies delete BACKUP_POLICY
gcloud netapp backup-policies delete BACKUP_POLICY
gcloud netapp backup-policies delete BACKUP_POLICY --async
```

- `--location`: The location of the backup_policy. To set the `location` attribute: * provide…
- `--async`: Return immediately, without waiting for the operation in progress to complete.

### `describe`

Show metadata for a Cloud NetApp Volumes Backup Policy.

```bash
gcloud netapp backup-policies describe BACKUP_POLICY
gcloud netapp backup-policies describe BACKUP_POLICY
gcloud netapp backup-policies describe BACKUP_POLICY --location=us-central1
```

- `--location`: The location of the backup_policy. To set the `location` attribute: * provide…

### `list`

List Cloud NetApp Volumes Backup Policies.

```bash
gcloud netapp backup-policies list
gcloud netapp backup-policies list
gcloud netapp backup-policies list --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a Cloud NetApp Volumes Backup Policies.

```bash
gcloud netapp backup-policies update BACKUP_POLICY
gcloud netapp backup-policies update BACKUP_POLICY --location=us-central1 --enabled=True --daily-backup-limit=5 --weekly-backup-limit=3 --monthly-backup-limit=2
gcloud netapp backup-policies update BACKUP_POLICY --async --location=us-central1 --enabled=True --daily-backup-limit=5 --weekly-backup-limit=3 --monthly-backup-limit=2
```

- `--location`: The location of the backup_policy. To set the `location` attribute: * provide…
- `--enabled`: The Boolean value indiciating whether backups are made automatically according…
- `--daily-backup-limit`: Maximum number of daily backups to keep. Note that the minimum daily backup…
- `--weekly-backup-limit`: Number of weekly backups to keep. Note that the sum of daily, weekly and…
- `--monthly-backup-limit`: Number of monthly backups to keep. Note that the sum of daily, weekly and…

Flags: `--async`, `--description` (+3 more: `--help`)
