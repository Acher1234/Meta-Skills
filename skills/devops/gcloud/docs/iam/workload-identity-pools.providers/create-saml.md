# `gcloud iam workload-identity-pools providers`

Manage IAM workload identity pool providers. Back to [workload-identity-pools.providers](../workload-identity-pools.providers.md).

### `create-saml`  ⚠️ write

Create a new SAML workload identity pool provider.

```bash
gcloud iam workload-identity-pools providers create-saml PROVIDER --attribute-mapping --idp-metadata-path
gcloud iam workload-identity-pools providers create-saml my-workload-identity-pool-provider --location="global" --workload-identity-pool="my-workload-identity-pool" --display-name="My workload pool provider" --description="My workload pool provider description" --disabled --attribute-mapping="google.subject=assertion.sub" --attribute-condition="true" --idp-metadata-path="path/to/metadata/file.xml"
```

- `--attribute-mapping`: Maps attributes from authentication credentials issued by an external identity…
- `--idp-metadata-path`: XML file with configuration metadata for the SAML identity provider. The…
- `--location`: The location name. To set the `location` attribute: * provide the argument…
- `--workload-identity-pool`: The ID to use for the pool, which becomes the final component of the resource…
- `--display-name`: A display name for the provider. Cannot exceed 32 characters.

Flags: `--attribute-condition`, `--description`, `--disabled`
