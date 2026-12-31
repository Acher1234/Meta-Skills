# `gcloud metastore services backups`

Manage backups under Dataproc Metastore services. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add an IAM policy binding to a backup.

```bash
gcloud metastore services backups add-iam-policy-binding BACKUP --member --role
gcloud metastore services backups add-iam-policy-binding my-backup --member='user:test-user@gmail.com' --role='roles/metastore.admin'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--location`: The location of the Dataproc Metastore service. If not specified, will use…

Flags: `--service`

### `create`  ⚠️ write

Backup a service.

```bash
gcloud metastore services backups create BACKUP
gcloud metastore services backups create my-backup --service=my-service --description='test description'
```

- `--location`: The location of the Dataproc Metastore service. If not specified, will use…
- `--service`: The identifier of the Dataproc Metastore service To set the `service`…
- `--description`: The description of this backup.

Flags: `--async`

### `delete`  ⚠️ write

Delete a service backup.

```bash
gcloud metastore services backups delete BACKUP
gcloud metastore services backups delete my-backup --service=my-service
```

- `--location`: The location of the Dataproc Metastore service. If not specified, will use…
- `--service`: The identifier of the Dataproc Metastore service To set the `service`…

Flags: `--async`

### `describe`

Describe a backup.

```bash
gcloud metastore services backups describe BACKUP
gcloud metastore services backups describe my-backup --service=my-service
```

- `--location`: The location of the Dataproc Metastore service. If not specified, will use…
- `--service`: The identifier of the Dataproc Metastore service To set the `service`…

### `get-iam-policy`

Get the IAM policy for the backup.

```bash
gcloud metastore services backups get-iam-policy BACKUP
gcloud metastore services backups get-iam-policy my-backup
```

- `--location`: The location of the Dataproc Metastore service. If not specified, will use…

Flags: `--filter`, `--limit`, `--page-size`, `--service`, `--sort-by`

### `list`

List backups under a Dataproc Metastore service.

```bash
gcloud metastore services backups list --service
gcloud metastore services backups list --service=my-service
gcloud metastore services backups list --service=- --location=-
```

- `--service`: ID of the service or fully qualified identifier for the service. To set the…
- `--location`: The location of the Dataproc Metastore service. If not specified, will use…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `remove-iam-policy-binding`  ⚠️ write

Remove an IAM policy binding from a backup.

```bash
gcloud metastore services backups remove-iam-policy-binding BACKUP --member --role
gcloud metastore services backups remove-iam-policy-binding my-backup --member='user:test-user@gmail.com' --role='roles/metastore.admin'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--location`: The location of the Dataproc Metastore service. If not specified, will use…

Flags: `--service`

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a backup.

```bash
gcloud metastore services backups set-iam-policy BACKUP POLICY_FILE
gcloud metastore services backups set-iam-policy my-backup policy.json
```

- `--location`: The location of the Dataproc Metastore service. If not specified, will use…

Flags: `--service`
