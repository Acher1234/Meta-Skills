# `gcloud spanner backup-schedules`

Manage Cloud Spanner backup schedules. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add IAM policy binding to a Cloud Spanner backup schedule.

```bash
gcloud spanner backup-schedules add-iam-policy-binding BACKUP_SCHEDULE --member --role
gcloud spanner backup-schedules add-iam-policy-binding backup-schedule-id --instance=instance-id --database=database-id --member='user:test-user@gmail.com' --role='roles/editor'
gcloud spanner backup-schedules add-iam-policy-binding backup-schedule-id --instance=instance-id --database=database-id --member='user:test-user@gmail.com' --role='roles/editor' --condition='expression=request.time < timestamp("2026-01-01T00:00:00Z"),title=expires_end_of_2025,description=Expires at midnight on 2025-12-31'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--instance`: The name of the Cloud Spanner instance. To set the `instance` attribute: *…
- `--database`: The name of the Cloud Spanner database. To set the `database` attribute: *…
- `--condition`: A condition to include in the binding. When the condition is explicitly…

Flags: `--condition-from-file`

### `create`  ⚠️ write

Create a Cloud Spanner backup schedule.

```bash
gcloud spanner backup-schedules create BACKUP_SCHEDULE --backup-type --cron --retention-duration
gcloud spanner backup-schedules create backup-schedule-id --instance=instance-id --database=database-id --cron="0 2 * * *" --retention-duration=2w --backup-type=full-backup
```

- `--cron`: Textual representation of the crontab. User can customize the backup frequency…
- `--retention-duration`: The retention duration of a backup that must be at least 6 hours and at most…
- `--backup-type`: Type of backups created by this schedule. Supported backup types:…
- `--instance`: The Cloud Spanner instance for the backup-schedule. To set the `instance`…
- `--database`: The Cloud Spanner database for the backup-schedule. To set the `database`…

Flags: `--encryption-type`, `--kms-key`, `--kms-keyring`, `--kms-keys`, `--kms-location`, `--kms-project`

### `delete`  ⚠️ write

Delete a Cloud Spanner backup schedule.

```bash
gcloud spanner backup-schedules delete BACKUP_SCHEDULE
gcloud spanner backup-schedules delete backup-schedule-id --instance=instance-id --database=database-id
```

- `--instance`: The Cloud Spanner instance for the backup-schedule. To set the `instance`…
- `--database`: The Cloud Spanner database for the backup-schedule. To set the `database`…

### `describe`

Describe a Cloud Spanner backup schedule.

```bash
gcloud spanner backup-schedules describe BACKUP_SCHEDULE
gcloud spanner backup-schedules describe backup-schedule-id --instance=instance-id --database=database-id
```

- `--instance`: The Cloud Spanner instance for the backup-schedule. To set the `instance`…
- `--database`: The Cloud Spanner database for the backup-schedule. To set the `database`…

### `get-iam-policy`

Get the IAM policy for a Cloud Spanner backup schedule.

```bash
gcloud spanner backup-schedules get-iam-policy BACKUP_SCHEDULE
gcloud spanner backup-schedules get-iam-policy backup-schedule-id --instance=instance-id --database=database-id
```

- `--instance`: The name of the Cloud Spanner instance. To set the `instance` attribute: *…
- `--database`: The name of the Cloud Spanner database. To set the `database` attribute: *…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List Cloud Spanner backup schedules.

```bash
gcloud spanner backup-schedules list --database
gcloud spanner backup-schedules list --instance=instance-id --database=database-id
```

- `--database`: ID of the database or fully qualified identifier for the database. To set the…
- `--instance`: The Cloud Spanner instance for the database. To set the `instance` attribute:…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `remove-iam-policy-binding`  ⚠️ write

Remove IAM policy binding of a Cloud Spanner backup schedule.

```bash
gcloud spanner backup-schedules remove-iam-policy-binding BACKUP_SCHEDULE --member --role
gcloud spanner backup-schedules remove-iam-policy-binding backup-schedule-id --instance=instance-id --database=database-id --member='user:test-user@gmail.com' --role='roles/editor'
gcloud spanner backup-schedules remove-iam-policy-binding backup-schedule-id --instance=instance-id --database=database-id --member='user:test-user@gmail.com' --role='roles/editor' --condition='expression=request.time < timestamp("2026-01-01T00:00:00Z"),title=expires_end_of_2025,description=Expires at midnight on 2025-12-31'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--instance`: The name of the Cloud Spanner instance. To set the `instance` attribute: *…
- `--database`: The name of the Cloud Spanner database. To set the `database` attribute: *…
- `--condition`: The condition of the binding that you want to remove. When the condition is…

Flags: `--all`, `--condition-from-file`

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a Cloud Spanner backup schedule.

```bash
gcloud spanner backup-schedules set-iam-policy BACKUP_SCHEDULE POLICY_FILE
gcloud spanner backup-schedules set-iam-policy backup-schedule-id --instance=instance-id --database=database-id policy.json
```

- `--instance`: The name of the Cloud Spanner instance. To set the `instance` attribute: *…
- `--database`: The name of the Cloud Spanner database. To set the `database` attribute: *…

### `update`  ⚠️ write

Update a Cloud Spanner backup schedule.

```bash
gcloud spanner backup-schedules update BACKUP_SCHEDULE
gcloud spanner backup-schedules update backup-schedule-id --instance=instance-id --database=database-id --cron="0 2 * * *" --retention-duration=2w --encryption-type=GOOGLE_DEFAULT_ENCRYPTION
```

- `--instance`: The Cloud Spanner instance for the backup-schedule. To set the `instance`…
- `--database`: The Cloud Spanner database for the backup-schedule. To set the `database`…
- `--cron`: Textual representation of the crontab. User can customize the backup frequency…
- `--retention-duration`: The retention duration of a backup that must be at least 6 hours and at most…
- `--encryption-type`: The encryption type of the backup. _ENCRYPTION_TYPE_ must be one of:…

Flags: `--kms-key`, `--kms-keyring`, `--kms-keys`, `--kms-location`, `--kms-project`
