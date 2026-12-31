# `gcloud iam workload-identity-pools`

Manage IAM workload identity pools. Back to [workload-identity-pools](../workload-identity-pools.md).

### `remove-iam-policy-binding`  ⚠️ write

Remove IAM policy binding from a workload identity pool.

```bash
gcloud iam workload-identity-pools remove-iam-policy-binding WORKLOAD_IDENTITY_POOL --member --role
gcloud iam workload-identity-pools remove-iam-policy-binding my-workload-identity-pool --location="global" --member='user:test-user@gmail.com' --role='roles/iam.workloadIdentityPoolViewer'
gcloud iam workload-identity-pools remove-iam-policy-binding my-workload-identity-pool --location="global" --member='allAuthenticatedUsers' --role='roles/iam.workloadIdentityPoolViewer'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--location`: The location name. To set the `location` attribute: * provide the argument…

Flags: `--all`, `--condition`, `--condition-from-file`
