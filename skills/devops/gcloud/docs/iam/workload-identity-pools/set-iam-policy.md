# `gcloud iam workload-identity-pools`

Manage IAM workload identity pools. Back to [workload-identity-pools](../workload-identity-pools.md).

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a workload identity pool.

```bash
gcloud iam workload-identity-pools set-iam-policy WORKLOAD_IDENTITY_POOL POLICY_FILE
gcloud iam workload-identity-pools set-iam-policy my-workload-identity-pool policy.json --location="global"
```

- `--location`: The location name. To set the `location` attribute: * provide the argument…
