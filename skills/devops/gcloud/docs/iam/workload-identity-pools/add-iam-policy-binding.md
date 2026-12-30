# `gcloud iam workload-identity-pools`

Manage IAM workload identity pools. Back to [workload-identity-pools](../workload-identity-pools.md).

### `add-iam-policy-binding`  ⚠️ write

Add IAM policy binding for a workload identity pool.

```bash
gcloud iam workload-identity-pools add-iam-policy-binding WORKLOAD_IDENTITY_POOL --member --role
gcloud iam workload-identity-pools add-iam-policy-binding my-workload-identity-pool --location="global" --member='user:test-user@gmail.com' --role='roles/iam.workloadIdentityPoolViewer'
gcloud iam workload-identity-pools add-iam-policy-binding my-workload-identity-pool --location="global" --member='allAuthenticatedUsers' --role='roles/iam.workloadIdentityPoolViewer'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--location`: The location name. To set the `location` attribute: * provide the argument…

Flags: `--condition`, `--condition-from-file`
