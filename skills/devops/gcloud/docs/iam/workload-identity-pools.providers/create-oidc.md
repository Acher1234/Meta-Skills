# `gcloud iam workload-identity-pools providers`

Manage IAM workload identity pool providers. Back to [workload-identity-pools.providers](../workload-identity-pools.providers.md).

### `create-oidc`  ⚠️ write

Create a new OIDC workload identity pool provider.

```bash
gcloud iam workload-identity-pools providers create-oidc PROVIDER --attribute-mapping --issuer-uri
gcloud iam workload-identity-pools providers create-oidc my-workload-identity-pool-provider --location="global" --workload-identity-pool="my-workload-identity-pool" --display-name="My workload pool provider" --description="My workload pool provider description" --disabled --attribute-mapping="google.subject=assertion.sub" --attribute-condition="true" --issuer-uri="https://test-idp.com" --discovery-uri=https://test-idp.com/.well-known/custom-openid-configuration --allowed-audiences="https://test-audience-1.com","https://test-audience-2.com" --jwk-json-path="path/to/jwk.json" --actor-providers=projects/123/locations/global/workloadIdentityPools/my-workload-identity-pool/providers/actor-provider-1,projects/123/locations/global/workloadIdentityPools/my-workload-identity-pool/providers/actor-provider-2
```

- `--attribute-mapping`: Maps attributes from authentication credentials issued by an external identity…
- `--issuer-uri`: The OIDC issuer URL.
- `--location`: The location name. To set the `location` attribute: * provide the argument…
- `--workload-identity-pool`: The ID to use for the pool, which becomes the final component of the resource…
- `--display-name`: A display name for the provider. Cannot exceed 32 characters.

Flags: `--actor-providers`, `--allowed-audiences`, `--attribute-condition`, `--description`, `--disabled`, `--discovery-uri`, `--jwk-json-path`
