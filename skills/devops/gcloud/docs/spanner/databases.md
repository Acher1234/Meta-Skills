# `gcloud spanner databases`

Manage Cloud Spanner databases. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add IAM policy binding to a Cloud Spanner database.

```bash
gcloud spanner databases add-iam-policy-binding DATABASE --member --role
gcloud spanner databases add-iam-policy-binding my-database --instance='my-instance' --member='user:test-user@gmail.com' --role='roles/editor'
gcloud spanner databases add-iam-policy-binding my-database --instance='my-instance' --member='user:test-user@gmail.com' --role='roles/spanner.databaseAdmin' --condition='expression=request.time < timestamp("2019-01-01T00:00:00Z"),title=expires_end_of_2018,description=Expires at midnight on 2018-12-31'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--instance`: The name of the Cloud Spanner instance. To set the `instance` attribute: *…
- `--condition`: A condition to include in the binding. When the condition is explicitly…

Flags: `--condition-from-file`

### `change-quorum`  ⚠️ write

Change quorum of a Cloud Spanner database.

```bash
gcloud spanner databases change-quorum DATABASE
gcloud spanner databases change-quorum my-database-id --instance=my-instance-id --dual-region
gcloud spanner databases change-quorum my-database-id --instance=my-instance-id --single-region --serving-location=asia-south1
```

- `--instance`: The Cloud Spanner instance for the database. To set the `instance` attribute:…
- `--dual-region`: Switch to dual-region quorum type.
- `--single-region`: Switch to single-region quorum type.
- `--serving-location`: The cloud Spanner location.

Flags: `--etag`

### `create`  ⚠️ write

Create a Cloud Spanner database.

```bash
gcloud spanner databases create DATABASE
gcloud spanner databases create testdb --instance=my-instance-id
gcloud spanner databases create testdb --instance=my-instance-id --ddl='CREATE TABLE mytable (a INT64, b INT64) PRIMARY KEY(a)'
```

- `--instance`: The Cloud Spanner instance for the database. To set the `instance` attribute:…
- `--ddl`: Semi-colon separated DDL (data definition language) statements to run inside…

Flags: `--async`, `--database-dialect`, `--ddl-file`, `--kms-key`, `--kms-keyring`, `--kms-keys`, `--kms-location`, `--kms-project`, `--proto-descriptors-file`

### `delete`  ⚠️ write

Delete a Cloud Spanner database.

```bash
gcloud spanner databases delete DATABASE
gcloud spanner databases delete my-database-id --instance=my-instance-id
```

- `--instance`: The Cloud Spanner instance for the database. To set the `instance` attribute:…

### `describe`

Describe a Cloud Spanner database.

```bash
gcloud spanner databases describe DATABASE
gcloud spanner databases describe my-database-id --instance=my-instance-id
```

- `--instance`: The Cloud Spanner instance for the database. To set the `instance` attribute:…

### `execute-sql`  ⚠️ write

Executes a SQL query against a Cloud Spanner database.

```bash
gcloud spanner databases execute-sql DATABASE --sql
gcloud spanner databases execute-sql example-database --instance=example-instance --sql='SELECT * FROM MyTable WHERE MyKey = 1'
```

- `--sql`: The SQL query to issue to the database. Cloud Spanner SQL is described at…
- `--instance`: The Cloud Spanner instance for the database. To set the `instance` attribute:…

Flags: `--database-role`, `--enable-partitioned-dml`, `--priority`, `--query-mode`, `--read-timestamp`, `--strong`, `--timeout`

### `get-iam-policy`

Get the IAM policy for a Cloud Spanner database.

```bash
gcloud spanner databases get-iam-policy DATABASE
gcloud spanner databases get-iam-policy my-database-id
```

Flags: `--filter`, `--instance`, `--limit`, `--page-size`, `--sort-by`

### `list`

List the Cloud Spanner databases contained within the given instance.

```bash
gcloud spanner databases list
gcloud spanner databases list --instance=my-instance-id
```

- `--instance`: ID of the instance or fully qualified identifier for the instance. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `remove-iam-policy-binding`  ⚠️ write

Remove IAM policy binding of a Cloud Spanner database.

```bash
gcloud spanner databases remove-iam-policy-binding DATABASE --member --role
gcloud spanner databases remove-iam-policy-binding my-database --instance='my-instance' --member='user:test-user@gmail.com' --role='roles/editor'
gcloud spanner databases remove-iam-policy-binding my-database --instance='my-instance' --member='user:test-user@gmail.com' --role='roles/spanner.databaseAdmin' --condition='expression=request.time < timestamp("2019-01-01T00:00:00Z"),title=expires_end_of_2018,description=Expires at midnight on 2018-12-31'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--instance`: The name of the Cloud Spanner instance. To set the `instance` attribute: *…
- `--condition`: The condition of the binding that you want to remove. When the condition is…

Flags: `--all`, `--condition-from-file`

### `restore`  ⚠️ write

Restore a Cloud Spanner database.

```bash
gcloud spanner databases restore --destination-database --source-backup
gcloud spanner databases restore --source-backup=BACKUP_ID --source-instance=SOURCE_INSTANCE --destination-database=DATABASE --destination-instance=INSTANCE_NAME
gcloud spanner databases restore --source-backup=projects/PROJECT_ID/instances/SOURCE_INSTANCE_ID/backups/BACKUP_ID --destination-database=projects/PROJECT_ID/instances/SOURCE_INSTANCE_ID/databases/DATABASE_ID
```

- `--source-backup`: ID of the backup or fully qualified identifier for the backup. To set the…
- `--destination-database`: ID of the database or fully qualified identifier for the database. To set the…
- `--source-instance`: The Cloud Spanner instance for the backup. To set the `instance` attribute: *…
- `--destination-instance`: The Cloud Spanner instance for the database. To set the `instance` attribute:…

Flags: `--async`, `--encryption-type`, `--kms-key`, `--kms-keyring`, `--kms-keys`, `--kms-location`, `--kms-project`

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a Cloud Spanner database.

```bash
gcloud spanner databases set-iam-policy DATABASE POLICY_FILE
gcloud spanner databases set-iam-policy my-database-id --instance=my-instance-id policy.json
```

- `--instance`: The Cloud Spanner instance for the database. To set the `instance` attribute:…

### `update`  ⚠️ write

Update a Cloud Spanner database.

```bash
gcloud spanner databases update DATABASE
gcloud spanner databases update my-database --enable-drop-protection
gcloud spanner databases update my-database --no-enable-drop-protection
```

- `--enable-drop-protection`: Enable database deletion protection on this database. Use…

Flags: `--async`, `--instance`, `--kms-keys` (+1 more: `--help`)
