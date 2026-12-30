# `gcloud spanner operations`

Manage Cloud Spanner operations. Back to [index](index.md).

### `cancel`  ⚠️ write

Cancel a Cloud Spanner operation.

```bash
gcloud spanner operations cancel OPERATION-ID (--instance \| --instance-config)
gcloud spanner operations cancel _auto_12345 --instance=my-instance-id
gcloud spanner operations cancel  _auto_12345 --instance=my-instance-id --database=my-database-id
```

- `--instance-config`: The ID of the instance configuration the operation is executing on.
- `--instance`: The ID of the instance the operation is executing on.
- `--database`: For a database operation, the name of the database the operation is executing…

Flags: `--backup`, `--instance-partition`

### `describe`

Describe a Cloud Spanner operation.

```bash
gcloud spanner operations describe OPERATION-ID (--instance \| --instance-config)
gcloud spanner operations describe _auto_12345 --instance=my-instance-id
gcloud spanner operations describe  _auto_12345 --instance=my-instance-id --database=my-database-id
```

- `--instance-config`: The ID of the instance configuration the operation is executing on.
- `--instance`: The ID of the instance the operation is executing on.
- `--database`: For a database operation, the name of the database the operation is executing…

Flags: `--backup`, `--instance-partition`

### `list`

List the Cloud Spanner operations.

```bash
gcloud spanner operations list (--instance \| --instance-config)
gcloud spanner operations list --instance=my-instance-id --type=INSTANCE
gcloud spanner operations list --instance=my-instance-id --type=BACKUP
```

- `--instance-config`: The ID of the instance configuration the operation is executing on.
- `--instance`: The ID of the instance the operation is executing on.
- `--type`: (optional) List only the operations of the given type. _TYPE_ must be one of:…

Flags: `--backup`, `--database`, `--filter`, `--instance-partition`, `--limit`, `--page-size`, `--sort-by`, `--uri`
