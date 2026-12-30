# `gcloud iam workload-identity-pools managed-identities`

Manage IAM workload identity pool managed identities. Back to [workload-identity-pools.managed-identities](../workload-identity-pools.managed-identities.md).

### `list-attestation-rules`

List the attestation rules on a workload identity pool managed identity.

```bash
gcloud iam workload-identity-pools managed-identities list-attestation-rules MANAGED_IDENTITY
gcloud iam workload-identity-pools managed-identities list-attestation-rules my-managed-identity --namespace="my-namespace"             --workload-identity-pool="my-workload-identity-pool"             --location="global"             --container-id-filter="projects/123,projects/456"
```

- `--location`: The location name. To set the `location` attribute: * provide the argument…
- `--namespace`: The ID to use for the namespace. This value must be 2-63 characters, and may…
- `--workload-identity-pool`: The ID to use for the pool, which becomes the final component of the resource…
- `--container-id-filter`: Apply a filter on the container ids of the attestation rules being listed.…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`
