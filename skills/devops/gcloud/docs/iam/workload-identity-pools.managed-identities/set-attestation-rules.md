# `gcloud iam workload-identity-pools managed-identities`

Manage IAM workload identity pool managed identities. Back to [workload-identity-pools.managed-identities](../workload-identity-pools.managed-identities.md).

### `set-attestation-rules`  ⚠️ write

Set attestation rules on a workload identity pool managed identity.

```bash
gcloud iam workload-identity-pools managed-identities set-attestation-rules MANAGED_IDENTITY --policy-file
gcloud iam workload-identity-pools managed-identities set-attestation-rules my-managed-identity --namespace="my-namespace"             --workload-identity-pool="my-workload-identity-pool"             --location="global"             --policy-file="policy.json"
```

- `--policy-file`: Path to a local JSON-formatted or YAML-formatted file containing an…
- `--location`: The location name. To set the `location` attribute: * provide the argument…
- `--namespace`: The ID to use for the namespace. This value must be 2-63 characters, and may…
- `--workload-identity-pool`: The ID to use for the pool, which becomes the final component of the resource…

Flags: `--async`
