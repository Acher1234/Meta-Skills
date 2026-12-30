# `gcloud iam workload-identity-pools`

Manage IAM workload identity pools. Back to [workload-identity-pools](../workload-identity-pools.md).

### `get-iam-policy`

Get the IAM policy for a workload identity pool.

```bash
gcloud iam workload-identity-pools get-iam-policy WORKLOAD_IDENTITY_POOL
gcloud iam workload-identity-pools get-iam-policy my-workload-identity-pool --location="global"
gcloud iam workload-identity-pools get-iam-policy my-workload-identity-pool --location="global" --format=json
```

- `--location`: The location name. To set the `location` attribute: * provide the argument…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`
