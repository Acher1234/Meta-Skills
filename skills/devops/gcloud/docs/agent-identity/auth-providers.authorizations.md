# `gcloud agent-identity auth-providers authorizations`

Manage Authorization resources. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add IAM policy binding to an Agent Identity authorization.

```bash
gcloud agent-identity auth-providers authorizations add-iam-policy-binding AUTHORIZATION --member --role
gcloud agent-identity auth-providers authorizations add-iam-policy-binding my-auth --auth-provider=my-auth-provider --location='us-central1' --member='user:test-user@gmail.com' --role='roles/agentidentity.user'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--location`: The location id of the authorization resource. To set the `location`…
- `--auth-provider`: The authProvider id of the authorization resource. To set the `auth-provider`…

Flags: `--endpoint-mode`

### `delete`  ⚠️ write

Delete an authorization.

```bash
gcloud agent-identity auth-providers authorizations delete AUTHORIZATION
gcloud agent-identity auth-providers authorizations delete my-auth --auth-provider=my-auth-provider --location=us-central1 --project=my-project
```

- `--location`: The location id of the authorization resource. To set the `location`…
- `--auth-provider`: The authProvider id of the authorization resource. To set the `auth-provider`…

Flags: `--endpoint-mode`, `--request-id`

### `describe`

Describe an authorization.

```bash
gcloud agent-identity auth-providers authorizations describe AUTHORIZATION
gcloud agent-identity auth-providers authorizations describe my-auth --auth-provider=my-auth-provider --location=us-central1 --project=my-project
```

- `--location`: The location id of the authorization resource. To set the `location`…
- `--auth-provider`: The authProvider id of the authorization resource. To set the `auth-provider`…

Flags: `--endpoint-mode`

### `get-iam-policy`

Get the IAM policy for an Agent Identity authorization.

```bash
gcloud agent-identity auth-providers authorizations get-iam-policy AUTHORIZATION
gcloud agent-identity auth-providers authorizations get-iam-policy my-auth --auth-provider=my-auth-provider --location=LOCATION
```

- `--location`: The location id of the authorization resource. To set the `location`…
- `--auth-provider`: The authProvider id of the authorization resource. To set the `auth-provider`…

Flags: `--endpoint-mode`, `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List authorizations.

```bash
gcloud agent-identity auth-providers authorizations list --auth-provider
gcloud agent-identity auth-providers authorizations list --auth-provider=my-auth-provider --location=us-central1 --project=my-project
```

- `--auth-provider`: ID of the authProvider or fully qualified identifier for the authProvider. To…
- `--location`: The location id of the authProvider resource. To set the `location` attribute:…

Flags: `--endpoint-mode`, `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `remove-iam-policy-binding`  ⚠️ write

Remove IAM policy binding from an Agent Identity authorization.

```bash
gcloud agent-identity auth-providers authorizations remove-iam-policy-binding AUTHORIZATION --member --role
gcloud agent-identity auth-providers authorizations remove-iam-policy-binding my-auth --auth-provider=my-auth-provider --location='us-central1' --member='user:test-user@gmail.com' --role='roles/agentidentity.user'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--location`: The location id of the authorization resource. To set the `location`…
- `--auth-provider`: The authProvider id of the authorization resource. To set the `auth-provider`…

Flags: `--endpoint-mode`

### `set-iam-policy`  ⚠️ write

Set the IAM policy for an Agent Identity authorization.

```bash
gcloud agent-identity auth-providers authorizations set-iam-policy AUTHORIZATION POLICY_FILE
gcloud agent-identity auth-providers authorizations set-iam-policy my-auth policy.json --auth-provider=my-auth-provider --location=us-central1
```

- `--location`: The location id of the authorization resource. To set the `location`…
- `--auth-provider`: The authProvider id of the authorization resource. To set the `auth-provider`…

Flags: `--endpoint-mode`

### `test-iam-permissions`

Test IAM permissions for an Agent Identity authorization.

```bash
gcloud agent-identity auth-providers authorizations test-iam-permissions AUTHORIZATION --permissions
gcloud agent-identity auth-providers authorizations test-iam-permissions my-auth --auth-provider=my-auth-provider --location=us-central1 --permissions=agentidentity.authorizations.get
```

- `--permissions`: The permissions to test.
- `--location`: The location id of the authorization resource. To set the `location`…
- `--auth-provider`: The authProvider id of the authorization resource. To set the `auth-provider`…

Flags: `--endpoint-mode`
