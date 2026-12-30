# `gcloud sql instances`

Provide commands for managing Cloud SQL instances. Back to [instances](../instances.md).

### `get-latest-recovery-time`

Displays the latest recovery time to which a Cloud SQL instance can be restored to.

```bash
gcloud sql instances get-latest-recovery-time INSTANCE
gcloud sql instances get-latest-recovery-time instance-foo
gcloud sql instances get-latest-recovery-time instance-foo --source-instance-deletion-time '2012-11-15T16:19:00.094Z'
```

- `--source-instance-deletion-time`: The deletion time of the source instance. This is used to identify the…
