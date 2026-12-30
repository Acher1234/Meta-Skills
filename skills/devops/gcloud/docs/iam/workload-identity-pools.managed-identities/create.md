# `gcloud iam workload-identity-pools managed-identities`

Manage IAM workload identity pool managed identities. Back to [workload-identity-pools.managed-identities](../workload-identity-pools.managed-identities.md).

### `create`  ⚠️ write

Create a workload identity pool managed identity.

```bash
gcloud iam workload-identity-pools managed-identities create MANAGED_IDENTITY
gcloud iam workload-identity-pools managed-identities create my-managed-identity --location="global" --workload-identity-pool="my-workload-identity-pool" --namespace="my-namespace" --description="My managed identity description" --disabled
```

- `--location`: The location name. To set the `location` attribute: * provide the argument…
- `--workload-identity-pool`: The ID to use for the pool, which becomes the final component of the resource…
- `--namespace`: The ID to use for the namespace. This value must be 2-63 characters, and may…
- `--description`: A description of the managed identity.
- `--disabled`: Whether the managed identity is disabled. If disabled, credentials may no…

Flags: `--async`
