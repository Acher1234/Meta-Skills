# `gcloud sql instances`

Provide commands for managing Cloud SQL instances. Back to [instances](../instances.md).

### `switchover`  ⚠️ write

Switches over a Cloud SQL instance to one of its replicas.

```bash
gcloud sql instances switchover REPLICA
gcloud sql instances switchover replica-instance
```

Flags: `--async`, `--db-timeout`
