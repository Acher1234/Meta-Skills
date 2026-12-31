# `gcloud agent-identity auth-providers`

Manage Auth Provider resources. Back to [auth-providers](../auth-providers.md).

### `revoke-authorization`  ⚠️ write

Revoke authorization for a user on an auth provider.

```bash
gcloud agent-identity auth-providers revoke-authorization AUTH_PROVIDER --user-id
gcloud agent-identity auth-providers revoke-authorization my-auth-provider --user-id=my-user --location=global --project=my-project
```

- `--user-id`: The identity of the user to revoke authorization for.
- `--location`: The location id of the authProvider resource. To set the `location` attribute:…

Flags: `--endpoint-mode`
