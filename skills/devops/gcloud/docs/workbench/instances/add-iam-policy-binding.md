# `gcloud workbench instances`

Workbench Instances command group. Back to [instances](../instances.md).

### `add-iam-policy-binding`  ⚠️ write

Adds IAM policy binding for a workbench instance.

```bash
gcloud workbench instances add-iam-policy-binding INSTANCE --member --role
gcloud workbench instances add-iam-policy-binding --member='user:test-user@gmail.com' --role='roles/notebooks.admin' example-instance --location=us-central1-a
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--location`: The location of the workbench instance. To set the `location` attribute: *…
