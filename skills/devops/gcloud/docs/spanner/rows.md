# `gcloud spanner rows`

Manage the rows in Cloud Spanner databases. Back to [index](index.md).

### `delete`  ⚠️ write

Delete a row in a Cloud Spanner database.

```bash
gcloud spanner rows delete --database --keys --table
```

- `--database`: ID of the database or fully qualified identifier for the database. To set the…
- `--keys`: The primary key values of the row to delete.
- `--table`: The Cloud Spanner table name.

Flags: `--instance`

### `insert`  ⚠️ write

Insert a row in a Cloud Spanner database.

```bash
gcloud spanner rows insert --data --database --table
```

- `--data`: The column names and values for the row being added. For complicated input…
- `--database`: ID of the database or fully qualified identifier for the database. To set the…
- `--table`: The Cloud Spanner table name.

Flags: `--instance`

### `update`  ⚠️ write

Update a row in a Cloud Spanner database.

```bash
gcloud spanner rows update --data --database --table
```

- `--data`: The column names and values for the row being updated. For complicated input…
- `--database`: ID of the database or fully qualified identifier for the database. To set the…
- `--table`: The Cloud Spanner table name.

Flags: `--instance`
