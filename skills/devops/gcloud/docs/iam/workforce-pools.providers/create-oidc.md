# `gcloud iam workforce-pools providers`

Create and manage workforce pool providers. Back to [workforce-pools.providers](../workforce-pools.providers.md).

### `create-oidc`  ⚠️ write

Create a new OIDC workforce pool provider.

```bash
gcloud iam workforce-pools providers create-oidc PROVIDER --attribute-mapping --client-id --issuer-uri --web-sso-assertion-claims-behavior --web-sso-response-type
gcloud iam workforce-pools providers create-oidc my-workforce-pool-provider --workforce-pool="my-workforce-pool" --location="global" --display-name="My Workforce Pool Provider" --description="My workforce pool provider description." --disabled --detailed-audit-logging --attribute-mapping="google.subject=assertion.sub" --attribute-condition="true" --client-id="client-id" --client-secret-value="client-secret" --issuer-uri="https://test-idp.com" --web-sso-response-type="code" --web-sso-assertion-claims-behavior="merge-user-info-over-id-token-claims" --web-sso-additional-scopes="groups,photos" --jwk-json-path="path/to/jwk.json"
```

- `--attribute-mapping`: Maps claims from the authentication credentials issued by the Identity…
- `--client-id`: The OIDC client ID. This must match the audience claim of the JWT issued by…
- `--issuer-uri`: The OIDC issuer URI. Must be a valid URI using the 'https' scheme.
- `--web-sso-response-type`: Response Type to request for in the OIDC Authorization Request for web…
- `--web-sso-assertion-claims-behavior`: The behavior for how OIDC Claims are included in the `assertion` object used…

Flags: `--async`, `--attribute-condition`, `--attribute-sync-interval`, `--client-secret-value`, `--description`, `--detailed-audit-logging`, `--disabled`, `--display-name`, `--extended-attributes-client-id`, `--extended-attributes-client-secret-value`, `--extended-attributes-filter`, `--extended-attributes-issuer-uri`, `--extended-attributes-type`, `--extra-attributes-client-id`, `--extra-attributes-client-secret-value`, `--extra-attributes-filter`, `--extra-attributes-issuer-uri`, `--extra-attributes-type`, `--jwk-json-path`, `--location` (+4 more: `--help`)
