# `gcloud iam workload-identity-pools managed-identities`

Manage IAM workload identity pool managed identities. Back to [workload-identity-pools.managed-identities](../workload-identity-pools.managed-identities.md).

### `remove-attestation-rule`  ⚠️ write

Remove an attestation rule on a workload identity pool managed identity.

```bash
gcloud iam workload-identity-pools managed-identities remove-attestation-rule MANAGED_IDENTITY --google-cloud-resource
gcloud iam workload-identity-pools managed-identities remove-attestation-rule my-managed-identity --namespace="my-namespace"             --workload-identity-pool="my-workload-identity-pool"             --location="global"             --google-cloud-resource="//compute.googleapis.com/projects/123/type/Instance/attached_service_account.uid/12345"
```

- `--google-cloud-resource`: A single workload operating on Google Cloud. This will be set in the…
- `--location`: The location name. To set the `location` attribute: * provide the argument…
- `--namespace`: The ID to use for the namespace. This value must be 2-63 characters, and may…
- `--workload-identity-pool`: The ID to use for the pool, which becomes the final component of the resource…

Flags: `--async`
