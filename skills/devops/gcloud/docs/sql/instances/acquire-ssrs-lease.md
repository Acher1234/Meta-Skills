# `gcloud sql instances`

Provide commands for managing Cloud SQL instances. Back to [instances](../instances.md).

### `acquire-ssrs-lease`  ⚠️ write

Acquires a SQL Server Reporting Services lease on a Cloud SQL instance.

```bash
gcloud sql instances acquire-ssrs-lease INSTANCE --report-database --service-login --setup-login
gcloud sql instances acquire-ssrs-lease instance-foo --setup-login=setuplogin --service-login=reportuser --report-database=ReportServer --duration=4h
```

- `--setup-login`: Existing login in the Cloud SQL for SQL Server instance that is used as the…
- `--service-login`: Existing login in the Cloud SQL for SQL Server instance that is used as the…
- `--report-database`: Existing or new report database name in the Cloud SQL for SQL Server instance…
- `--duration`: Time duration, in hours, that the lease will be active to allow SSRS setup.…
