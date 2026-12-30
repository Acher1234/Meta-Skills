# `gcloud spanner backups`

Manage Cloud Spanner backups. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add IAM policy binding to a Cloud Spanner backup.

```bash
gcloud spanner backups add-iam-policy-binding BACKUP --member --role
gcloud spanner backups add-iam-policy-binding example-backup --instance='example-instance' --member='user:test-user@gmail.com' --role='roles/spanner.backupAdmin'
gcloud spanner backups add-iam-policy-binding example-backup --instance='example-instance' --member='user:test-user@gmail.com' --role='roles/spanner.backupAdmin' --condition='expression=request.time < timestamp("2019-01-01T00:00:00Z"),title=expires_end_of_2018,description=Expires at midnight on 2018-12-31'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--instance`: The name of the Cloud Spanner instance. To set the `instance` attribute: *…
- `--condition`: A condition to include in the binding. When the condition is explicitly…

Flags: `--condition-from-file`

### `copy`  ⚠️ write

Copies a backup of a Cloud Spanner database.

```bash
gcloud spanner backups copy --destination-backup (--expiration-date \| --retention-period) --source-backup
gcloud spanner backups copy --source-instance=SOURCE_INSTANCE_ID --source-backup=SOURCE_BACKUP_ID  --destination-instance=DESTINATION_INSTANCE_ID --destination-backup=DESTINATION_BACKUP_ID --expiration-date=2020-03-29T10:49:41Z
gcloud spanner backups copy --source-backup=projects/SOURCE_PROJECT_ID/instances/SOURCE_INSTANCE_ID/backups/SOURCE_BACKUP_ID --destination-backup=projects/DESTINATION_PROJECT_ID/instances/DESTINATION_INSTANCE_ID/backups/DESTINATION_BACKUP_ID --expiration-date=2020-03-29T10:49:41Z
```

- `--retention-period`: Retention period of the backup relative from now, must be at least 6 hours and…
- `--source-backup`: ID of the backup or fully qualified identifier for the backup. To set the…
- `--destination-backup`: ID of the backup or fully qualified identifier for the backup. To set the…
- `--expiration-date`: Expiration time of the backup, must be at least 6 hours and at most 366 days…
- `--source-instance`: The Cloud Spanner instance for the backup. To set the `instance` attribute: *…

Flags: `--async`, `--destination-instance`, `--encryption-type`, `--kms-key`, `--kms-keyring`, `--kms-keys`, `--kms-location`, `--kms-project`

### `create`  ⚠️ write

Creates a backup of a Cloud Spanner database.

```bash
gcloud spanner backups create BACKUP --database (--expiration-date \| --retention-period)
gcloud spanner backups create BACKUP_ID --instance=INSTANCE_NAME --database=DATABASE --expiration-date=2020-03-29T10:49:41Z --async
gcloud spanner backups create BACKUP_ID --instance=INSTANCE_NAME --database=DATABASE --retention-period=2w
```

- `--database`: ID of the database from which the backup will be created.
- `--expiration-date`: Expiration time of the backup, must be at least 6 hours and at most 30 days…
- `--retention-period`: Retention period of the backup relative from now, must be at least 6 hours and…
- `--instance`: The Cloud Spanner instance for the backup. To set the `instance` attribute: *…
- `--async`: Return immediately, without waiting for the operation in progress to complete.

Flags: `--encryption-type`, `--kms-key`, `--kms-keyring`, `--kms-keys`, `--kms-location`, `--kms-project`, `--version-time`

### `delete`  ⚠️ write

Delete an existing backup.

```bash
gcloud spanner backups delete BACKUP
gcloud spanner backups delete BACKUP_NAME --instance=INSTANCE_NAME
```

- `--instance`: The name of the Cloud Spanner instance. To set the `instance` attribute: *…

### `describe`

Retrieves information about a backup.

```bash
gcloud spanner backups describe BACKUP
gcloud spanner backups describe BACKUP_ID --instance=INSTANCE_NAME
```

- `--instance`: The name of the Cloud Spanner instance. To set the `instance` attribute: *…

### `get-iam-policy`

Get the IAM policy for a Cloud Spanner backup.

```bash
gcloud spanner backups get-iam-policy BACKUP
gcloud spanner backups get-iam-policy example-backup --instance=example-instance
```

- `--instance`: The name of the Cloud Spanner instance. To set the `instance` attribute: *…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List existing Cloud Spanner Cloud Spanner backups.

```bash
gcloud spanner backups list
gcloud spanner backups list --instance=INSTANCE_NAME
gcloud spanner backups list --instance=INSTANCE_NAME --database=DATABASE
```

- `--instance`: ID of the instance or fully qualified identifier for the instance. To set the…
- `--database`: ID of the source database. The database flag will take precedence over filters…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `remove-iam-policy-binding`  ⚠️ write

Remove IAM policy binding of a Cloud Spanner backup.

```bash
gcloud spanner backups remove-iam-policy-binding BACKUP --member --role
gcloud spanner backups remove-iam-policy-binding example-backup --instance='example-instance' --member='user:test-user@gmail.com' --role='roles/spanner.backupAdmin'
gcloud spanner backups remove-iam-policy-binding example-backup --instance='example-instance' --member='user:test-user@gmail.com' --role='roles/spanner.backupAdmin' --condition='expression=request.time < timestamp("2019-01-01T00:00:00Z"),title=expires_end_of_2018,description=Expires at midnight on 2018-12-31'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--instance`: The name of the Cloud Spanner instance. To set the `instance` attribute: *…
- `--condition`: The condition of the binding that you want to remove. When the condition is…

Flags: `--all`, `--condition-from-file`

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a Cloud Spanner backup.

```bash
gcloud spanner backups set-iam-policy BACKUP POLICY_FILE
gcloud spanner backups set-iam-policy example-backup --instance=example-instance policy.json
```

- `--instance`: The name of the Cloud Spanner instance. To set the `instance` attribute: *…

### `update-metadata`  ⚠️ write

Updates the metadata of a Cloud Spanner a backup.

```bash
gcloud spanner backups update-metadata BACKUP (--expiration-date \| --retention-period)
gcloud spanner backups update-metadata BACKUP_ID --instance=INSTANCE_NAME --expiration-date=2020-03-29T10:49:41Z
gcloud spanner backups update-metadata BACKUP_ID --instance=INSTANCE_NAME --retention-period=2w
```

- `--expiration-date`: Expiration time of the backup, must be at least 6 hours and at most 366 days…
- `--retention-period`: Retention period of the backup relative from now, must be at least 6 hours and…
- `--instance`: The name of the Cloud Spanner instance. To set the `instance` attribute: *…
