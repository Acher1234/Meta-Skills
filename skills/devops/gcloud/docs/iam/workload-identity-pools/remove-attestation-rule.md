# `gcloud iam workload-identity-pools`

Manage IAM workload identity pools. Back to [workload-identity-pools](../workload-identity-pools.md).

### `remove-attestation-rule`  ⚠️ write

Remove an attestation rule on a workload identity pool.

```bash
gcloud iam workload-identity-pools remove-attestation-rule WORKLOAD_IDENTITY_POOL --google-cloud-resource
gcloud iam workload-identity-pools remove-attestation-rule my-pool             --location="global"             --google-cloud-resource="//run.googleapis.com/projects/123/type/Service/*"
```

- `--google-cloud-resource`: A single workload operating on Google Cloud. This will be set in the…
- `--location`: The location name. To set the `location` attribute: * provide the argument…

Flags: `--async`
