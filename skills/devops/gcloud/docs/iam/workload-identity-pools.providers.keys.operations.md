# `gcloud iam workload-identity-pools providers keys operations`

Manage IAM workload identity pool provider key long running operations. Back to [index](index.md).

### `describe`

Describe a workload identity pool provider key operation.

```bash
gcloud iam workload-identity-pools providers keys operations describe OPERATION
gcloud iam workload-identity-pools providers keys operations describe my-operation --workload-identity-pool="my-pool" --provider="my-provider" --key="my-key" --location="global"
```

- `--location`: The location name. To set the `location` attribute: * provide the argument…
- `--workload-identity-pool`: The ID to use for the pool, which becomes the final component of the resource…
- `--provider`: The ID for the provider, which becomes the final component of the resource…
- `--key`: The ID for the key, which becomes the final component of the resource name.…
