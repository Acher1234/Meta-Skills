# `gcloud iam workload-identity-pools`

Manage IAM workload identity pools. Back to [workload-identity-pools](../workload-identity-pools.md).

### `add-attestation-rule`  ⚠️ write

Add an attestation rule on a workload identity pool.

```bash
gcloud iam workload-identity-pools add-attestation-rule WORKLOAD_IDENTITY_POOL --google-cloud-resource
gcloud iam workload-identity-pools add-attestation-rule my-pool             --location="global"             --google-cloud-resource="//run.googleapis.com/projects/123/type/Service/*"
```

- `--google-cloud-resource`: A single workload running on Google Cloud. This will be set in the attestation…
- `--location`: The location name. To set the `location` attribute: * provide the argument…

Flags: `--async`
