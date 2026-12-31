# `gcloud workbench instances`

Workbench Instances command group. Back to [instances](../instances.md).

### `remove-iam-policy-binding`  ⚠️ write

Removes IAM policy binding for a workbench instance.

```bash
gcloud workbench instances remove-iam-policy-binding INSTANCE --member --role
gcloud workbench instances remove-iam-policy-binding example-instance --member='user:test-user@gmail.com' --role='roles/editor' --location=us-central1-a
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--location`: The location of the workbench instance. To set the `location` attribute: *…
