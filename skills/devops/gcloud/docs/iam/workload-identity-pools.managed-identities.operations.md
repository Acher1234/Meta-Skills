# `gcloud iam workload-identity-pools managed-identities operations`

Manage IAM workload identity pool managed identity long running operations. Back to [index](index.md).

### `describe`

Describe a workload identity pool managed identity operation.

```bash
gcloud iam workload-identity-pools managed-identities operations describe OPERATION
gcloud iam workload-identity-pools managed-identities operations describe my-operation --workload-identity-pool="my-workload-identity-pool" --namespace="my-namespace" --managed-identity="my-managed-identity" --location="global"
```

- `--location`: The location name. To set the `location` attribute: * provide the argument…
- `--workload-identity-pool`: The ID to use for the pool, which becomes the final component of the resource…
- `--namespace`: The ID to use for the namespace. This value must be 2-63 characters, and may…
- `--managed-identity`: The ID to use for the managed identity. This value must be 2-63 characters and…
