# `gcloud bigtable backups`

Manage Cloud Bigtable backups. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add an IAM policy binding to a Cloud Bigtable Backup.

```bash
gcloud bigtable backups add-iam-policy-binding BACKUP --member --role
gcloud bigtable backups add-iam-policy-binding my-backup --instance=`my-instance` --cluster=`my-cluster` --member=`user:test-user@gmail.com` --role=`roles/editor`
gcloud bigtable backups add-iam-policy-binding my-backup --instance=`my-instance` --cluster=`my-cluster` --member=`user:test-user@gmail.com` --role=`roles/bigtable.admin` --condition=`expression=request.time < timestamp("2021-01-01T00:00:00Z"),title=expires_end_of_2020,description=Expires at midnight on 2020-12-31`
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--instance`: Name of the Bigtable instance. To set the `instance` attribute: * provide the…
- `--cluster`: Name of the Bigtable cluster. To set the `cluster` attribute: * provide the…
- `--condition`: A condition to include in the binding. When the condition is explicitly…

Flags: `--condition-from-file`

### `copy`  ⚠️ write

Copy a Cloud Bigtable backup to a new backup.

```bash
gcloud bigtable backups copy --destination-backup (--expiration-date \| --retention-period) --source-backup
gcloud bigtable backups copy --source-instance=SOURCE_INSTANCE --source-cluster=SOURCE_CLUSTER  --source-backup=SOURCE_BACKUP --destination-instance=DESTINATION_INSTANCE --destination-cluster=DESTINATION_CLUSTER --destination-backup=DESTINATION_BACKUP --expiration-date=2023-09-01T10:49:41Z
gcloud bigtable backups copy --source-backup=projects/SOURCE_PROJECT/instances/SOURCE_INSTANCE/clusters/SOURCE_CLUSTER/backups/SOURCE_BACKUP --destination-backup=projects/DESTINATION_PROJECT/instances/DESTINATION_INSTANCE/clusters/DESTINATION_CLUSTER/backups/DESTINATION_BACKUP --expiration-date=2022-08-01T10:49:41Z
```

- `--retention-period`: Retention period of the backup relative from now, must be at least 6 hours and…
- `--source-backup`: ID of the backup or fully qualified identifier for the backup. To set the…
- `--destination-backup`: ID of the backup or fully qualified identifier for the backup. To set the…
- `--expiration-date`: Expiration time of the backup, must be at least 6 hours and at most 30 days…
- `--source-instance`: Bigtable instance for the backup. To set the `instance` attribute: * provide…

Flags: `--async`, `--destination-cluster`, `--destination-instance`, `--destination-project`, `--source-cluster`, `--source-project`

### `create`  ⚠️ write

Creates a backup of a Cloud Bigtable table.

```bash
gcloud bigtable backups create BACKUP (--expiration-date \| --retention-period) --table
gcloud bigtable backups create BACKUP_NAME --instance=INSTANCE_NAME --cluster=CLUSTER_NAME
gcloud bigtable backups create BACKUP_NAME --instance=INSTANCE_NAME --cluster=CLUSTER_NAME
```

- `--expiration-date`: Absolute expiration time of the backup. From the time the request is received,…
- `--retention-period`: Retention period of the backup relative from now; must be: - At least 6 hours…
- `--table`: ID of the table from which the backup will be created.
- `--instance`: Name of the Bigtable instance. To set the `instance` attribute: * provide the…
- `--cluster`: Name of the Bigtable cluster. To set the `cluster` attribute: * provide the…

Flags: `--async`, `--backup-type`, `--hot-to-standard-time`

### `delete`  ⚠️ write

Delete an existing backup.

```bash
gcloud bigtable backups delete BACKUP
gcloud bigtable backups delete BACKUP_NAME --instance=INSTANCE_NAME --cluster=CLUSTER_NAME
```

- `--instance`: Name of the Bigtable instance. To set the `instance` attribute: * provide the…
- `--cluster`: Name of the Bigtable cluster. To set the `cluster` attribute: * provide the…

### `describe`

Retrieves information about a backup.

```bash
gcloud bigtable backups describe BACKUP
gcloud bigtable backups describe BACKUP_NAME --instance=INSTANCE_NAME --cluster=CLUSTER_NAME
```

- `--instance`: Name of the Bigtable instance. To set the `instance` attribute: * provide the…
- `--cluster`: Name of the Bigtable cluster. To set the `cluster` attribute: * provide the…

### `get-iam-policy`

Get an IAM policy on a Cloud Bigtable Backup.

```bash
gcloud bigtable backups get-iam-policy BACKUP
gcloud bigtable backups get-iam-policy my-backup --instance=`my-instance` --cluster=`my-cluster`
```

- `--instance`: Name of the Bigtable instance. To set the `instance` attribute: * provide the…
- `--cluster`: Name of the Bigtable cluster. To set the `cluster` attribute: * provide the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List existing Bigtable backups.

```bash
gcloud bigtable backups list
gcloud bigtable backups list --instance=INSTANCE_NAME
gcloud bigtable backups list --instance=INSTANCE_NAME --cluster=CLUSTER_NAME
```

- `--instance`: ID of the instance or fully qualified identifier for the instance. To set the…
- `--cluster`: ID of the cluster or fully qualified identifier for the cluster. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `remove-iam-policy-binding`  ⚠️ write

Remove an IAM policy binding from a Cloud Bigtable Backup.

```bash
gcloud bigtable backups remove-iam-policy-binding BACKUP --member --role
gcloud bigtable backups remove-iam-policy-binding my-backup --instance=`my-instance` --cluster=`my-cluster` --member=`user:test-user@gmail.com` --role=`roles/editor`
gcloud bigtable backups remove-iam-policy-binding my-backup --instance=`my-instance` --cluster=`my-cluster` --member=`user:test-user@gmail.com` --role=`roles/bigtable.admin` --condition=`expression=request.time < timestamp("2021-01-01T00:00:00Z"),title=expires_end_of_2020,description=Expires at midnight on 2020-12-31`
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--instance`: Name of the Bigtable instance. To set the `instance` attribute: * provide the…
- `--cluster`: Name of the Bigtable cluster. To set the `cluster` attribute: * provide the…
- `--condition`: The condition of the binding that you want to remove. When the condition is…

Flags: `--all`, `--condition-from-file`

### `set-iam-policy`  ⚠️ write

Set an IAM policy on a Cloud Bigtable Backup.

```bash
gcloud bigtable backups set-iam-policy BACKUP POLICY_FILE
gcloud bigtable backups set-iam-policy my-backup --instance=`my-instance` --cluster=`my-cluster` my-policy
```

- `--instance`: Name of the Bigtable instance. To set the `instance` attribute: * provide the…
- `--cluster`: Name of the Bigtable cluster. To set the `cluster` attribute: * provide the…

### `update`  ⚠️ write

Update a backup, only supported for the following fields: --expiration-date and --retention-period.

```bash
gcloud bigtable backups update BACKUP
gcloud bigtable backups update BACKUP_NAME --instance=INSTANCE_NAME --cluster=CLUSTER_NAME
gcloud bigtable backups update BACKUP_NAME --instance=INSTANCE_NAME --cluster=CLUSTER_NAME
```

- `--instance`: Name of the Bigtable instance. To set the `instance` attribute: * provide the…
- `--cluster`: Name of the Bigtable cluster. To set the `cluster` attribute: * provide the…

Flags: `--expiration-date`, `--hot-to-standard-time`, `--retention-period`
