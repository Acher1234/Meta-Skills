# `gcloud iam workload-identity-pools providers`

Manage IAM workload identity pool providers. Back to [workload-identity-pools.providers](../workload-identity-pools.providers.md).

### `update-oidc`  ⚠️ write

Update an OIDC workload identity pool provider.

```bash
gcloud iam workload-identity-pools providers update-oidc PROVIDER
gcloud iam workload-identity-pools providers update-oidc my-workload-identity-pool-provider --location="global" --workload-identity-pool="my-workload-identity-pool" --display-name="My workload pool provider" --description="My workload pool provider description" --disabled --attribute-mapping="google.subject=assertion.sub" --attribute-condition="true" --issuer-uri="https://test-idp.com" --discovery-uri=https://test-idp.com/.well-known/custom-openid-configuration --allowed-audiences="https://test-audience-1.com","https://test-audience-2.com" --jwk-json-path="path/to/jwk.json" --actor-providers=projects/123/locations/global/workloadIdentityPools/my-workload-identity-pool/providers/actor-provider-1,projects/123/locations/global/workloadIdentityPools/my-workload-identity-pool/providers/actor-provider-2
```

- `--location`: The location name. To set the `location` attribute: * provide the argument…
- `--workload-identity-pool`: The ID to use for the pool, which becomes the final component of the resource…
- `--display-name`: A display name for the provider. Cannot exceed 32 characters.
- `--description`: A description for the provider. Cannot exceed 256 characters.
- `--disabled`: Whether the provider is disabled. You cannot use a disabled provider to…

Flags: `--actor-providers`, `--allowed-audiences`, `--attribute-condition`, `--attribute-mapping`, `--discovery-uri`, `--issuer-uri`, `--jwk-json-path`
