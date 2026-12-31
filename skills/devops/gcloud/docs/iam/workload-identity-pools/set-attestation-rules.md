# `gcloud iam workload-identity-pools`

Manage IAM workload identity pools. Back to [workload-identity-pools](../workload-identity-pools.md).

### `set-attestation-rules`  ⚠️ write

Set attestation rules on a workload identity pool.

```bash
gcloud iam workload-identity-pools set-attestation-rules WORKLOAD_IDENTITY_POOL --policy-file
gcloud iam workload-identity-pools set-attestation-rules my-pool             --location="global"             --policy-file="policy.json"
```

- `--policy-file`: Path to a local JSON-formatted or YAML-formatted file containing an…
- `--location`: The location name. To set the `location` attribute: * provide the argument…

Flags: `--async`
