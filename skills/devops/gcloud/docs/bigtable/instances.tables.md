# `gcloud bigtable instances tables`

Query Cloud Bigtable tables. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add an IAM policy binding to a Cloud Bigtable table.

```bash
gcloud bigtable instances tables add-iam-policy-binding TABLE --member --role
gcloud bigtable instances tables add-iam-policy-binding my-table --instance=`my-instance` --member=`user:test-user@gmail.com` --role=`roles/editor`
gcloud bigtable instances tables add-iam-policy-binding my-table --instance=`my-instance` --member=`user:test-user@gmail.com` --role=`roles/bigtable.admin` --condition=`expression=request.time < timestamp("2020-01-01T00:00:00Z"),title=expires_end_of_2019,description=Expires at midnight on 2019-12-31`
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--instance`: Name of the Bigtable instance. To set the `instance` attribute: * provide the…
- `--condition`: A condition to include in the binding. When the condition is explicitly…

Flags: `--condition-from-file`

### `create`  ⚠️ write

Create a new Cloud Bigtable table.

```bash
gcloud bigtable instances tables create TABLE --column-families
gcloud bigtable instances tables create my-table --instance=my-instance --column-families="my-family"
gcloud bigtable instances tables create my-table --instance=my-instance --column-families="my-family:maxage=864000s" --splits=car,key
```

- `--column-families`: A double-quote (`"`) wrapped list of family name and corresponding garbage…
- `--instance`: Name of the Bigtable instance. To set the `instance` attribute: * provide the…
- `--splits`: Row keys where the table should initially be split. For example: `car,key`

Flags: `--automated-backup-keep-hot-duration`, `--automated-backup-locations`, `--automated-backup-retention-period`, `--change-stream-retention-period`, `--deletion-protection`, `--enable-automated-backup`, `--row-key-schema-definition-file`, `--row-key-schema-pre-encoded-bytes`, `--timestamp-granularity`

### `delete`  ⚠️ write

Delete a Cloud Bigtable table.

```bash
gcloud bigtable instances tables delete TABLE
gcloud bigtable instances tables delete my-table --instance=my-instance
```

- `--instance`: Name of the Bigtable instance. To set the `instance` attribute: * provide the…

### `describe`

Retrieve information about a table.

```bash
gcloud bigtable instances tables describe TABLE
gcloud bigtable instances tables describe TABLE_NAME --instance=INSTANCE_NAME
```

- `--instance`: Name of the Bigtable instance. To set the `instance` attribute: * provide the…

Flags: `--view`

### `get-iam-policy`

Get an IAM policy on a Cloud Bigtable table.

```bash
gcloud bigtable instances tables get-iam-policy TABLE
gcloud bigtable instances tables get-iam-policy my-table --instance=`my-instance`
```

- `--instance`: Name of the Bigtable instance. To set the `instance` attribute: * provide the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List existing Bigtable instance tables.

```bash
gcloud bigtable instances tables list --instances
```

- `--instances`: ID of the instances.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `remove-iam-policy-binding`  ⚠️ write

Remove an IAM policy binding from a Cloud Bigtable table.

```bash
gcloud bigtable instances tables remove-iam-policy-binding TABLE --member --role
gcloud bigtable instances tables remove-iam-policy-binding my-table --instance=`my-instance` --member=`user:test-user@gmail.com` --role=`roles/editor`
gcloud bigtable instances tables remove-iam-policy-binding my-table --instance=`my-instance` --member=`user:test-user@gmail.com` --role=`roles/bigtable.admin` --condition=`expression=request.time < timestamp("2020-01-01T00:00:00Z"),title=expires_end_of_2019,description=Expires at midnight on 2019-12-31`
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--instance`: Name of the Bigtable instance. To set the `instance` attribute: * provide the…
- `--condition`: The condition of the binding that you want to remove. When the condition is…

Flags: `--all`, `--condition-from-file`

### `restore`  ⚠️ write

Restore a Cloud Bigtable backup to a new table.

```bash
gcloud bigtable instances tables restore --destination --source
gcloud bigtable instances tables restore --source-instance=instance1 --source-cluster=cluster1 --source=backup1 --destination-instance=instance1 --destination=table2
gcloud bigtable instances tables restore --source=projects/project1/instances/instance1/clusters/cluster1/backups/backup1 --destination=projects/project2/instances/instance2/tables/table2
```

- `--source`: ID of the backup or fully qualified identifier for the backup. To set the…
- `--destination`: ID of the table or fully qualified identifier for the table. To set the…
- `--source-instance`: Name of the Bigtable instance. To set the `instance` attribute: * provide the…
- `--source-cluster`: Name of the Bigtable cluster. To set the `cluster` attribute: * provide the…
- `--destination-instance`: Name of the Bigtable instance. To set the `instance` attribute: * provide the…

Flags: `--async`, `--automated-backup-keep-hot-duration`, `--automated-backup-locations`, `--automated-backup-retention-period`, `--deletion-protection`, `--enable-automated-backup`

### `set-iam-policy`  ⚠️ write

Set an IAM policy on a Cloud Bigtable table.

```bash
gcloud bigtable instances tables set-iam-policy TABLE POLICY_FILE
gcloud bigtable instances tables set-iam-policy my-table --instance=`my-instance` my-policy
```

- `--instance`: Name of the Bigtable instance. To set the `instance` attribute: * provide the…

### `undelete`  ⚠️ write

Undelete a previously deleted Cloud Bigtable table.

```bash
gcloud bigtable instances tables undelete TABLE
gcloud bigtable instances tables undelete my-table --instance=my-instance
```

- `--instance`: Name of the Bigtable instance. To set the `instance` attribute: * provide the…

Flags: `--async`

### `update`  ⚠️ write

Update an existing Cloud Bigtable table.

```bash
gcloud bigtable instances tables update TABLE
gcloud bigtable instances tables update my-table --instance=my-instance --deletion-protection
gcloud bigtable instances tables update my-table --instance=my-instance --no-deletion-protection
```

- `--instance`: Name of the Bigtable instance. To set the `instance` attribute: * provide the…
- `--deletion-protection`: Once specified, the table is deletion protected.

Flags: `--async`, `--automated-backup-keep-hot-duration`, `--automated-backup-locations`, `--automated-backup-retention-period`, `--change-stream-retention-period`, `--disable-automated-backup`, `--enable-automated-backup`, `--ignore-warnings`, `--row-key-schema-definition-file`, `--row-key-schema-pre-encoded-bytes` (+4 more: `--help`)
