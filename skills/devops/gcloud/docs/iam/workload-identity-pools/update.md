# `gcloud iam workload-identity-pools`

Manage IAM workload identity pools. Back to [workload-identity-pools](../workload-identity-pools.md).

### `update`  ⚠️ write

Update a workload identity pool.

```bash
gcloud iam workload-identity-pools update WORKLOAD_IDENTITY_POOL
gcloud iam workload-identity-pools update my-workload-identity-pool --location="global" --display-name="My workload pool" --description="My workload pool description" --disabled
```

- `--location`: The location name. To set the `location` attribute: * provide the argument…
- `--display-name`: A display name for the pool. Cannot exceed 32 characters.
- `--description`: A description of the pool. Cannot exceed 256 characters.
- `--disabled`: Whether the pool is disabled. You cannot use a disabled pool to exchange…

Flags: `--certificate-lifetime`, `--inline-certificate-issuance-config-file`, `--inline-trust-config-file`, `--key-algorithm`, `--rotation-window-percentage`, `--use-default-shared-ca`
