# `gcloud iam workload-identity-pools providers operations`

Manage IAM workload identity pool provider long running operations. Back to [index](index.md).

### `describe`

Describe a workload identity pool provider operation.

```bash
gcloud iam workload-identity-pools providers operations describe OPERATION
gcloud iam workload-identity-pools providers operations describe my-operation --workload-identity-pool="my-workload-identity-pool" --provider="my-provider" --location="global"
```

- `--location`: The location name. To set the `location` attribute: * provide the argument…
- `--workload-identity-pool`: The ID to use for the pool, which becomes the final component of the resource…
- `--provider`: The ID for the provider, which becomes the final component of the resource…
