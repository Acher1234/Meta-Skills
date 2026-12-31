# `gcloud iam workload-identity-pools providers`

Manage IAM workload identity pool providers. Back to [workload-identity-pools.providers](../workload-identity-pools.providers.md).

### `list`

List workload identity pool providers.

```bash
gcloud iam workload-identity-pools providers list --workload-identity-pool
gcloud iam workload-identity-pools providers list --workload-identity-pool="my-workload-identity-pool" --location="global" --show-deleted
```

- `--workload-identity-pool`: ID of the workload identity pool or fully qualified identifier for the…
- `--location`: The location name. To set the `location` attribute: * provide the argument…
- `--show-deleted`: Whether to return soft-deleted resources.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`
