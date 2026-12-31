# `gcloud sql instances`

Provide commands for managing Cloud SQL instances. Back to [instances](../instances.md).

### `pre-check-major-version-upgrade`  ⚠️ write

Performs pre-checks for a major version upgrade of a Cloud SQL instance.

```bash
gcloud sql instances pre-check-major-version-upgrade INSTANCE --target-database-version
gcloud sql instances pre-check-major-version-upgrade test-instance --target-database-version=POSTGRES_15
gcloud sql instances pre-check-major-version-upgrade test-instance --target-database-version=MYSQL_8_0
```

- `--target-database-version`: Target database version for the upgrade.

Flags: `--async`, `--max-runtime`
