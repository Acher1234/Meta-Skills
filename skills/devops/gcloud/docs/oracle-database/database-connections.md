# `gcloud oracle-database database-connections`

Manage Database Connection resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a new DatabaseConnection.

```bash
gcloud oracle-database database-connections create DATABASE_CONNECTION --connection-string
gcloud oracle-database database-connections create my-connection --location=us-east4 --display-name="my connection" \
```

- `--connection-string`: Oracle Easy Connect or TNS connection string. Example:…
- `--location`: For resources [database_connection, odb-network], provides fallback value for…
- `--display-name`: User-friendly display name for the connection.

Flags: `--async`, `--labels`, `--odb-network`, `--password-secret-version`, `--request-id`, `--secret`, `--username`, `--wallet-secret-version`

### `delete`  ⚠️ write

Delete a DatabaseConnection.

```bash
gcloud oracle-database database-connections delete DATABASE_CONNECTION
gcloud oracle-database database-connections delete my-connection --location=us-east4
```

- `--location`: The location id of the databaseConnection resource. To set the `location`…

Flags: `--async`, `--request-id`

### `describe`

Get details of a DatabaseConnection.

```bash
gcloud oracle-database database-connections describe DATABASE_CONNECTION
gcloud oracle-database database-connections describe my-connection --location=us-east4
```

- `--location`: The location id of the databaseConnection resource. To set the `location`…

### `execute-sql`  ⚠️ write

Execute a SQL statement on a DatabaseConnection.

```bash
gcloud oracle-database database-connections execute-sql DATABASE_CONNECTION --sql-statement
gcloud oracle-database database-connections execute-sql my-connection --location=us-east4 --sql-statement="SELECT 1 FROM DUAL"
gcloud oracle-database database-connections execute-sql my-connection --location=us-east4 --sql-statement="SELECT * FROM employees WHERE department_id = :dept_id AND status = :status" --params='name=dept_id,value=10' --params='name=status,value="ACTIVE"'
```

- `--sql-statement`: The SQL statement to execute.
- `--location`: The location id of the databaseConnection resource. To set the `location`…
- `--params`: Optional: Bind variables (parameters) to be used with the SQL statement.…

### `list`

List all DatabaseConnections.

```bash
gcloud oracle-database database-connections list --location
gcloud oracle-database database-connections list --location=us-east4
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `test`  ⚠️ write

Test connectivity of a DatabaseConnection.

```bash
gcloud oracle-database database-connections test DATABASE_CONNECTION
gcloud oracle-database database-connections test my-connection --location=us-east4
```

- `--location`: The location id of the databaseConnection resource. To set the `location`…

### `update`  ⚠️ write

Update a DatabaseConnection.

```bash
gcloud oracle-database database-connections update DATABASE_CONNECTION
gcloud oracle-database database-connections update my-connection --location=us-east4 --password-secret-version=projects/my-project/secrets/my-secret/versions/2
gcloud oracle-database database-connections update my-connection --location=us-east4 --update-labels=env=prod,team=oasis
```

- `--location`: The location id of the databaseConnection resource. To set the `location`…
- `--password-secret-version`: ID of the secretVersion or fully qualified identifier for the secretVersion.…
- `--update-labels`: Update labels value or add key value pair. Optional: Labels as key-value pairs…

Flags: `--async`, `--labels`, `--request-id`, `--secret`, `--wallet-secret-version` (+4 more: `--help`)
