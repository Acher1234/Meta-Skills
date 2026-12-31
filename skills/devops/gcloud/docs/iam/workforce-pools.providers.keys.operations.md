# `gcloud iam workforce-pools providers keys operations`

Manage IAM workforce pool provider key long-running operations. Back to [index](index.md).

### `describe`

Describe a workforce pool provider key operation.

```bash
gcloud iam workforce-pools providers keys operations describe OPERATION
gcloud iam workforce-pools providers keys operations describe my-operation --workforce-pool="my-workforce-pool" --provider="my-provider" --key="my-key" --location="global"
```

- `--location`: The location for the workforce pool. To set the `location` attribute: *…
- `--workforce-pool`: The ID to use for the workforce pool, which becomes the final component of the…
- `--provider`: The ID to use for the workforce pool provider, which becomes the final…
- `--key`: The ID for the key, which becomes the final component of the resource name.…
