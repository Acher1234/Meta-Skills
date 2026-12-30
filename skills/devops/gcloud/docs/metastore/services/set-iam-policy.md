# `gcloud metastore services`

Manage Dataproc Metastore services. Back to [services](../services.md).

### `set-iam-policy`  ⚠️ write

Set the IAM policy for the service.

```bash
gcloud metastore services set-iam-policy SERVICE POLICY_FILE
gcloud metastore services set-iam-policy my-service policy.json
```

- `--location`: The location of the Dataproc Metastore service. If not specified, will use…
