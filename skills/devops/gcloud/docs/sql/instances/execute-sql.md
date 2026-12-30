# `gcloud sql instances`

Provide commands for managing Cloud SQL instances. Back to [instances](../instances.md).

### `execute-sql`  ⚠️ write

Executes a statement on a Cloud SQL instance.

```bash
gcloud sql instances execute-sql INSTANCE --sql
gcloud sql instances execute-sql my-instance-name --sql="ALTER TABLE employees RENAME TO personnel;" --database=my-db
gcloud sql instances execute-sql my-instance-name --sql="ALTER TABLE employees RENAME TO personnel;" --database=my-db --user=my-user --password-secret-version=projects/my-project/locations/secret-location/secrets/my-secret/versions/latest
```

- `--sql`: SQL statement(s) to execute. It supports multiple statements as well. When it…
- `--database`: Database on which the statement is executed.
- `--user`: The database user to authenticate as. Used together with…
- `--password-secret-version`: The resource name of the Secret Manager secret holding the password for the…

Flags: `--partial-result-mode`, `--row-limit`
