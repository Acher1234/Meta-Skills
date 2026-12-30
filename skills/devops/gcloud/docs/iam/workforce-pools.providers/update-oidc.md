# `gcloud iam workforce-pools providers`

Create and manage workforce pool providers. Back to [workforce-pools.providers](../workforce-pools.providers.md).

### `update-oidc`  ⚠️ write

Update an OIDC workforce pool provider.

```bash
gcloud iam workforce-pools providers update-oidc PROVIDER
gcloud iam workforce-pools providers update-oidc my-workforce-pool-provider --workforce-pool="my-workforce-pool" --location="global" --display-name="My Workforce Pool Provider" --description="My workforce pool provider description." --disabled --detailed-audit-logging --attribute-mapping="google.subject=assertion.sub" --attribute-condition="true" --client-id="client-id" --client-secret-value="client-secret" --issuer-uri="https://test-idp.com" --web-sso-response-type="code" --web-sso-assertion-claims-behavior="merge-user-info-over-id-token-claims" --web-sso-additional-scopes="groups,photos" --jwk-json-path="path/to/jwk.json"
```

- `--location`: The location for the workforce pool. To set the `location` attribute: *…
- `--workforce-pool`: The ID to use for the workforce pool, which becomes the final component of the…
- `--display-name`: A display name for the workforce pool provider. Cannot exceed 32 characters in…
- `--description`: A description for the workforce pool provider. Cannot exceed 256 characters in…
- `--disabled`: Disables the workforce pool provider. You cannot use a disabled provider to…

Flags: `--async`, `--attribute-condition`, `--attribute-mapping`, `--attribute-sync-interval`, `--client-id`, `--client-secret-value`, `--detailed-audit-logging`, `--extended-attributes-client-id`, `--extended-attributes-client-secret-value`, `--extended-attributes-filter`, `--extended-attributes-issuer-uri`, `--extended-attributes-type`, `--extra-attributes-client-id`, `--extra-attributes-client-secret-value`, `--extra-attributes-filter`, `--extra-attributes-issuer-uri`, `--extra-attributes-type`, `--issuer-uri`, `--jwk-json-path`, `--scim-usage` (+9 more: `--help`)
