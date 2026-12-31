# `gcloud database-migration connection-profiles create`

Create Database Migration Service connection profiles. Back to [connection-profiles.create](../connection-profiles.create.md).

### `oracle`  ⚠️ write

Create a Database Migration Service connection profile for Oracle.

```bash
gcloud database-migration connection-profiles create oracle CONNECTION_PROFILE --database-service --host (--password \| --prompt-for-password) --port --username
gcloud database-migration connection-profiles create oracle my-profile --region=us-central1 --password=123456 --username=my-user --host=1.2.3.4 --port=5432
```

- `--database-service`: database service for the oracle connection profile.
- `--prompt-for-password`: Prompt for the password used to connect to the database.
- `--password`: Password for the user that Database Migration Service uses to connect to the…
- `--username`: Username that Database Migration Service uses to connect to the database.…
- `--host`: IP or hostname of the database. When `--psc-service-attachment` is also…

Flags: `--asm-host`, `--asm-password`, `--asm-port`, `--asm-service-name`, `--asm-user`, `--ca-certificate`, `--display-name`, `--endpoint-mode`, `--forward-ssh-hostname`, `--forward-ssh-password`, `--forward-ssh-port`, `--forward-ssh-private-key`, `--forward-ssh-username`, `--labels`, `--port`, `--private-connection`, `--region`, `--role`, `--static-ip-connectivity` (+1 more: `--help`)
