# `gcloud database-migration connection-profiles create`

Create Database Migration Service connection profiles. Back to [connection-profiles.create](../connection-profiles.create.md).

### `sqlserver`  ⚠️ write

Create a Database Migration Service connection profile for SQL Server.

```bash
gcloud database-migration connection-profiles create sqlserver CONNECTION_PROFILE
gcloud database-migration connection-profiles create sqlserver my-source-profile --region=us-central1 --gcs-bucket=bucket-name --gcs-prefix=prefix/path
gcloud database-migration connection-profiles create sqlserver my-dest-profile --region=us-central1 --cloudsql-instance=cloudsql-id
```

- `--region`: The Cloud region for the connection_profile. To set the `region` attribute: *…
- `--gcs-bucket`: Cloud Storage bucket for the source SQL Server connection profile where the…
- `--gcs-prefix`: Cloud Storage prefix path within the bucket for the source SQL Server…
- `--cloudsql-instance`: If the source or destination is a Cloud SQL database, then use this field to…

Flags: `--ca-certificate`, `--cloudsql-project-id`, `--database`, `--dbm-port`, `--display-name`, `--endpoint-mode`, `--forward-ssh-hostname`, `--forward-ssh-password`, `--forward-ssh-port`, `--forward-ssh-private-key`, `--forward-ssh-username`, `--host`, `--labels`, `--password`, `--port`, `--private-connection`, `--prompt-for-password`, `--provider`, `--psc-service-attachment`, `--role` (+5 more: `--help`)
