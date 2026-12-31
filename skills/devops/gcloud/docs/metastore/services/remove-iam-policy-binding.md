# `gcloud metastore services`

Manage Dataproc Metastore services. Back to [services](../services.md).

### `remove-iam-policy-binding`  ⚠️ write

Remove an IAM policy binding from a service.

```bash
gcloud metastore services remove-iam-policy-binding SERVICE --member --role
gcloud metastore services remove-iam-policy-binding my-service --member='user:test-user@gmail.com' --role='roles/metastore.admin'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--location`: The location of the Dataproc Metastore service. If not specified, will use…
