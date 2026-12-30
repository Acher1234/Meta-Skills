# `gcloud agent-identity auth-providers`

Manage Auth Provider resources. Back to [auth-providers](../auth-providers.md).

### `remove-iam-policy-binding`  ⚠️ write

Remove IAM policy binding from an Agent Identity authProvider.

```bash
gcloud agent-identity auth-providers remove-iam-policy-binding AUTH_PROVIDER --member --role
gcloud agent-identity auth-providers remove-iam-policy-binding my-auth-provider --location='us-central1' --member='user:test-user@gmail.com' --role='roles/agentidentity.user'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--location`: The location id of the authProvider resource. To set the `location` attribute:…

Flags: `--endpoint-mode`
