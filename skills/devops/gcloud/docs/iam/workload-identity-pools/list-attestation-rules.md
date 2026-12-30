# `gcloud iam workload-identity-pools`

Manage IAM workload identity pools. Back to [workload-identity-pools](../workload-identity-pools.md).

### `list-attestation-rules`

List the attestation rules on a workload identity pool.

```bash
gcloud iam workload-identity-pools list-attestation-rules WORKLOAD_IDENTITY_POOL
gcloud iam workload-identity-pools list-attestation-rules my-pool             --location="global"             --container-id-filter="projects/123,projects/456"
```

- `--location`: The location name. To set the `location` attribute: * provide the argument…
- `--container-id-filter`: Apply a filter on the container ids of the attestation rules being listed.…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`
