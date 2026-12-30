# `gcloud iam workload-identity-pools managed-identities`

Manage IAM workload identity pool managed identities. Back to [workload-identity-pools.managed-identities](../workload-identity-pools.managed-identities.md).

### `list`

List workload identity pool managed identities.

```bash
gcloud iam workload-identity-pools managed-identities list --namespace
gcloud iam workload-identity-pools managed-identities list --namespace="my-namespace" --workload-identity-pool="my-workload-identity-pool" --location="global" --show-deleted
```

- `--namespace`: ID of the workload identity pool namespace or fully qualified identifier for…
- `--location`: The location name. To set the `location` attribute: * provide the argument…
- `--workload-identity-pool`: The ID to use for the pool, which becomes the final component of the resource…
- `--show-deleted`: Whether to return soft-deleted resources.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`
