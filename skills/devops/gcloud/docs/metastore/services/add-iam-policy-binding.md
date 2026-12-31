# `gcloud metastore services`

Manage Dataproc Metastore services. Back to [services](../services.md).

### `add-iam-policy-binding`  ⚠️ write

Add an IAM policy binding to a service.

```bash
gcloud metastore services add-iam-policy-binding SERVICE --member --role
gcloud metastore services add-iam-policy-binding my-service --member='user:test-user@gmail.com' --role='roles/metastore.admin'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--location`: The location of the Dataproc Metastore service. If not specified, will use…
