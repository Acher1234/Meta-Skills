# `gcloud metastore services`

Manage Dataproc Metastore services. Back to [services](../services.md).

### `move-table-to-database`  ⚠️ write

Move table to another database.

```bash
gcloud metastore services move-table-to-database SERVICE --destination-db-name --source-db-name --table-name
gcloud metastore services move-table-to-database my-metastore-service --location=us-central1 --table_name=table_name_to_move --source_db_name=database_name_to_move --destination_db_name=destination_database_name
```

- `--destination-db-name`: The name of the database where the table should be moved.
- `--source-db-name`: The name of the database where the table resides.
- `--table-name`: The name of the table to be moved.
- `--location`: The location of the Dataproc Metastore service. If not specified, will use…

Flags: `--async`
