# `gcloud iam workforce-pools providers`

Create and manage workforce pool providers. Back to [workforce-pools.providers](../workforce-pools.providers.md).

### `create-saml`  ⚠️ write

Create a new SAML workforce pool provider.

```bash
gcloud iam workforce-pools providers create-saml PROVIDER --attribute-mapping --idp-metadata-path
gcloud iam workforce-pools providers create-saml my-workforce-pool-provider --workforce-pool="my-workforce-pool" --location="global" --display-name="My Workforce Pool Provider" --description="My workforce pool provider description." --disabled --detailed-audit-logging --attribute-mapping="google.subject=assertion.sub" --attribute-condition="true" --idp-metadata-path="path/to/metdata/file.xml"
```

- `--attribute-mapping`: Maps claims from the authentication credentials issued by the Identity…
- `--idp-metadata-path`: XML file with configuration metadata for the SAML identity provider. The…
- `--location`: The location for the workforce pool. To set the `location` attribute: *…
- `--workforce-pool`: The ID to use for the workforce pool, which becomes the final component of the…
- `--display-name`: A display name for the workforce pool provider. Cannot exceed 32 characters in…

Flags: `--async`, `--attribute-condition`, `--description`, `--detailed-audit-logging`, `--disabled`, `--extended-attributes-client-id`, `--extended-attributes-client-secret-value`, `--extended-attributes-filter`, `--extended-attributes-issuer-uri`, `--extended-attributes-type`, `--extra-attributes-client-id`, `--extra-attributes-client-secret-value`, `--extra-attributes-filter`, `--extra-attributes-issuer-uri`, `--extra-attributes-type`, `--scim-usage`, `--vendor-type`
