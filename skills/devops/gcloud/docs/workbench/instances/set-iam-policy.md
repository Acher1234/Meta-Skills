# `gcloud workbench instances`

Workbench Instances command group. Back to [instances](../instances.md).

### `set-iam-policy`  ⚠️ write

Sets the IAM policy for a workbench instance.

```bash
gcloud workbench instances set-iam-policy INSTANCE POLICY_FILE
gcloud workbench instances set-iam-policy my_instance --location=us-central1-a policy.json
```

- `--location`: The location of the workbench instance. To set the `location` attribute: *…
