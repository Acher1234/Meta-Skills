# `gcloud database-migration connection-profiles create`

Create Database Migration Service connection profiles. Back to [connection-profiles.create](../connection-profiles.create.md).

### `mysql`  ⚠️ write

Create a Database Migration Service connection profile for MySQL.

```bash
gcloud database-migration connection-profiles create mysql CONNECTION_PROFILE
gcloud database-migration connection-profiles create mysql my-profile --region=us-central1 --password=123456 --username=my-user --host=1.2.3.4 --port=3306
gcloud database-migration connection-profiles create mysql my-profile --region=us-central1 --password=123456 --username=my-user --host=1.2.3.4 --port=3306 --cloudsql-instance=my-instance --provider=CLOUDSQL
```

- `--region`: The Cloud region for the connection_profile. To set the `region` attribute: *…
- `--password`: Password for the user that Database Migration Service uses to connect to the…
- `--username`: Username that Database Migration Service uses to connect to the database.…
- `--host`: IP or hostname of the database. For PostgreSQL or MySQL destination profiles…
- `--port`: Network port of the database. For PostgreSQL or MySQL destination profiles…

Flags: `--ca-certificate`, `--client-certificate`, `--cloudsql-instance`, `--display-name`, `--endpoint-mode`, `--labels`, `--private-connection`, `--private-key`, `--prompt-for-password`, `--provider`, `--psc-service-attachment`, `--role`, `--ssl-type`, `--static-ip-connectivity` (+1 more: `--help`)
