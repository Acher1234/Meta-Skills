# `gcloud agent-identity auth-providers`

Manage Auth Provider resources. Back to [auth-providers](../auth-providers.md).

### `add-iam-policy-binding`  ⚠️ write

Add IAM policy binding to an Agent Identity authProvider.

```bash
gcloud agent-identity auth-providers add-iam-policy-binding AUTH_PROVIDER --member --role
gcloud agent-identity auth-providers add-iam-policy-binding my-auth-provider --location='us-central1' --member='user:test-user@gmail.com' --role='roles/agentidentity.user'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--location`: The location id of the authProvider resource. To set the `location` attribute:…

Flags: `--endpoint-mode`
