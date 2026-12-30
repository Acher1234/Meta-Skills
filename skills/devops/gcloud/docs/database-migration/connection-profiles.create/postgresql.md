# `gcloud database-migration connection-profiles create`

Create Database Migration Service connection profiles. Back to [connection-profiles.create](../connection-profiles.create.md).

### `postgresql`  ⚠️ write

Create a Database Migration Service connection profile for PostgreSQL.

```bash
gcloud database-migration connection-profiles create postgresql CONNECTION_PROFILE
gcloud database-migration connection-profiles create postgresql my-profile --region=us-central1 --password=123456 --username=my-user --host=1.2.3.4 --port=5432
gcloud database-migration connection-profiles create postgresql my-profile --region=us-central1 --password=123456 --username=my-user --host=1.2.3.4 --port=5432 --cloudsql-instance=my-instance
```

- `--region`: The Cloud region for the connection_profile. To set the `region` attribute: *…
- `--password`: Password for the user that Database Migration Service uses to connect to the…
- `--username`: Username that Database Migration Service uses to connect to the database.…
- `--host`: IP or hostname of the database. For PostgreSQL or MySQL destination profiles…
- `--port`: Network port of the database. For PostgreSQL or MySQL destination profiles…

Flags: `--alloydb-cluster`, `--ca-certificate`, `--client-certificate`, `--cloudsql-instance`, `--database`, `--display-name`, `--enable-iam-authentication`, `--endpoint-mode`, `--forward-ssh-hostname`, `--forward-ssh-password`, `--forward-ssh-port`, `--forward-ssh-private-key`, `--forward-ssh-username`, `--labels`, `--private-connection`, `--private-key`, `--prompt-for-password`, `--psc-service-attachment`, `--role`, `--ssl-flags` (+3 more: `--help`)
