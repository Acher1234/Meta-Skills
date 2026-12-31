# `gcloud iam workforce-pools providers`

Create and manage workforce pool providers. Back to [workforce-pools.providers](../workforce-pools.providers.md).

### `update-saml`  ⚠️ write

Update a new SAML workforce pool provider.

```bash
gcloud iam workforce-pools providers update-saml PROVIDER
gcloud iam workforce-pools providers update-saml my-workforce-pool-provider --workforce-pool="my-workforce-pool" --location="global" --display-name="My Workforce Pool Provider" --description="My workforce pool provider description." --disabled --detailed-audit-logging --attribute-mapping="google.subject=assertion.sub" --attribute-condition="true" --idp-metadata-path="path/to/metdata/file.xml"
```

- `--location`: The location for the workforce pool. To set the `location` attribute: *…
- `--workforce-pool`: The ID to use for the workforce pool, which becomes the final component of the…
- `--display-name`: A display name for the workforce pool provider. Cannot exceed 32 characters in…
- `--description`: A description for the workforce pool provider. Cannot exceed 256 characters in…
- `--disabled`: Disables the workforce pool provider. You cannot use a disabled provider to…

Flags: `--async`, `--attribute-condition`, `--attribute-mapping`, `--detailed-audit-logging`, `--extended-attributes-client-id`, `--extended-attributes-client-secret-value`, `--extended-attributes-filter`, `--extended-attributes-issuer-uri`, `--extended-attributes-type`, `--extra-attributes-client-id`, `--extra-attributes-client-secret-value`, `--extra-attributes-filter`, `--extra-attributes-issuer-uri`, `--extra-attributes-type`, `--idp-metadata-path`, `--scim-usage`, `--vendor-type` (+3 more: `--help`)
