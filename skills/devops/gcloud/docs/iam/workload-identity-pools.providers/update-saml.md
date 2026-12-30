# `gcloud iam workload-identity-pools providers`

Manage IAM workload identity pool providers. Back to [workload-identity-pools.providers](../workload-identity-pools.providers.md).

### `update-saml`  ⚠️ write

Update a SAML workload identity pool provider.

```bash
gcloud iam workload-identity-pools providers update-saml PROVIDER
gcloud iam workload-identity-pools providers update-saml my-workload-identity-pool-provider --location="global" --workload-identity-pool="my-workload-identity-pool" --display-name="My workload pool provider" --description="My workload pool provider description" --disabled --attribute-mapping="google.subject=assertion.sub" --attribute-condition="true" --idp-metadata-path="path/to/metadata/file.xml"
```

- `--location`: The location name. To set the `location` attribute: * provide the argument…
- `--workload-identity-pool`: The ID to use for the pool, which becomes the final component of the resource…
- `--display-name`: A display name for the provider. Cannot exceed 32 characters.
- `--description`: A description for the provider. Cannot exceed 256 characters.
- `--disabled`: Whether the provider is disabled. You cannot use a disabled provider to…

Flags: `--attribute-condition`, `--attribute-mapping`, `--idp-metadata-path`
