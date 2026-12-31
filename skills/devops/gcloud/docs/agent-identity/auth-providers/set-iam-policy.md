# `gcloud agent-identity auth-providers`

Manage Auth Provider resources. Back to [auth-providers](../auth-providers.md).

### `set-iam-policy`  ⚠️ write

Set the IAM policy for an Agent Identity authProvider.

```bash
gcloud agent-identity auth-providers set-iam-policy AUTH_PROVIDER POLICY_FILE
gcloud agent-identity auth-providers set-iam-policy my-auth-provider policy.json --location=us-central1
```

- `--location`: The location id of the authProvider resource. To set the `location` attribute:…

Flags: `--endpoint-mode`
