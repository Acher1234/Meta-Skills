# `gcloud iam workload-identity-pools providers`

Manage IAM workload identity pool providers. Back to [workload-identity-pools.providers](../workload-identity-pools.providers.md).

### `undelete`  ⚠️ write

Undelete a workload identity pool provider.

```bash
gcloud iam workload-identity-pools providers undelete PROVIDER
gcloud iam workload-identity-pools providers undelete my-workload-identity-pool-provider --workload-identity-pool="my-workload-identity-pool" --location="global"
```

- `--location`: The location name. To set the `location` attribute: * provide the argument…
- `--workload-identity-pool`: The ID to use for the pool, which becomes the final component of the resource…
