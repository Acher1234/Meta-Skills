# `gcloud agent-identity auth-providers`

Manage Auth Provider resources. Back to [auth-providers](../auth-providers.md).

### `create`  ⚠️ write

Create an auth provider.

```bash
gcloud agent-identity auth-providers create AUTH_PROVIDER
gcloud agent-identity auth-providers create my-auth-provider --location=us-central1 --project=my-project --api-key=my-api-key
```

- `--location`: For resources [auth_provider, xaa-auth-provider-id-token-input-jag], provides…
- `--api-key`: The API key for this auth provider.

Flags: `--allowed-scopes`, `--blocked-scopes`, `--connector-reference-auth-provider`, `--connector-reference-auth-provider-authorization-details`, `--description`, `--endpoint-mode`, `--labels`, `--request-id`, `--three-legged-oauth-authorization-url`, `--three-legged-oauth-client-id`, `--three-legged-oauth-client-secret`, `--three-legged-oauth-default-continue-uri`, `--three-legged-oauth-enable-pkce`, `--three-legged-oauth-token-url`, `--two-legged-oauth-client-id`, `--two-legged-oauth-client-secret`, `--two-legged-oauth-token-url`, `--workload-ids`, `--xaa-auth-provider-additional-parameters`, `--xaa-auth-provider-client-assertion-jwt-id` (+6 more: `--help`)
