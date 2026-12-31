# `gcloud sql instances`

Provide commands for managing Cloud SQL instances. Back to [instances](../instances.md).

### `clone`  ⚠️ write

Clones a Cloud SQL instance.

```bash
gcloud sql instances clone SOURCE DESTINATION
gcloud sql instances clone my-source-instance my-cloned-instance
gcloud sql instances clone my-source-instance my-cloned-instance --bin-log-file-name mysql-bin.000020 --bin-log-position 170
```

- `--bin-log-file-name`: The name of the binary log file. Enable point-in-time recovery on the source…
- `--bin-log-position`: Represents the state of an instance at any given point in time inside a binary…

Flags: `--async`, `--point-in-time`, `--preferred-secondary-zone`, `--preferred-zone`, `--restore-database-name`, `--source-instance-deletion-time`
