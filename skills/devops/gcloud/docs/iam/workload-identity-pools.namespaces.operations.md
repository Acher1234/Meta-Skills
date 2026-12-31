# `gcloud iam workload-identity-pools namespaces operations`

Manage IAM workload identity pool namespace long running operations. Back to [index](index.md).

### `describe`

Describe a workload identity pool namespace operation.

```bash
gcloud iam workload-identity-pools namespaces operations describe OPERATION
gcloud iam workload-identity-pools namespaces operations describe my-operation --workload-identity-pool="my-workload-identity-pool" --namespace="my-namespace" --location="global"
```

- `--location`: The location name. To set the `location` attribute: * provide the argument…
- `--workload-identity-pool`: The ID to use for the pool, which becomes the final component of the resource…
- `--namespace`: The ID to use for the namespace. This value must be 2-63 characters, and may…
