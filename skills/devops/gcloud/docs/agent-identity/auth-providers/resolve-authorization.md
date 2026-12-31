# `gcloud agent-identity auth-providers`

Manage Auth Provider resources. Back to [auth-providers](../auth-providers.md).

### `resolve-authorization`  ⚠️ write

Resolve authorization for a user on an auth provider.

```bash
gcloud agent-identity auth-providers resolve-authorization AUTH_PROVIDER --client-user-id
gcloud agent-identity auth-providers resolve-authorization my-auth-provider --client-user-id=my-user --location=us-central1 --project=my-project
```

- `--client-user-id`: User ID of the client for whom the authorization is resolved.
- `--location`: The location id of the authProvider resource. To set the `location` attribute:…

Flags: `--endpoint-mode`
