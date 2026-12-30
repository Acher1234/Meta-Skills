# `gcloud agent-identity auth-providers`

Manage Auth Provider resources. Back to [auth-providers](../auth-providers.md).

### `test-iam-permissions`

Test IAM permissions for an Agent Identity authProvider.

```bash
gcloud agent-identity auth-providers test-iam-permissions AUTH_PROVIDER --permissions
gcloud agent-identity auth-providers test-iam-permissions my-auth-provider --location=us-central1 --permissions=agentidentity.authProviders.get
```

- `--permissions`: The permissions to test.
- `--location`: The location id of the authProvider resource. To set the `location` attribute:…

Flags: `--endpoint-mode`
