# `gcloud container hub scopes`

Manage scopes of all your GKE fleets. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add IAM policy binding to a Fleet Scope.

```bash
gcloud container hub scopes add-iam-policy-binding SCOPE --member --role
gcloud container hub scopes add-iam-policy-binding my-scope --member='user:test-user@gmail.com' --role='roles/gkehub.scopeUser'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…

### `create`  ⚠️ write

Create a new fleet scope.

```bash
gcloud container hub scopes create SCOPE
gcloud container hub scopes create SCOPE_NAME
```

Flags: `--async`, `--labels`, `--namespace-labels`

### `delete`  ⚠️ write

Delete a fleet scope.

```bash
gcloud container hub scopes delete SCOPE
gcloud container hub scopes list
gcloud container hub scopes delete SCOPE_NAME
```

- `--location`: The location name. To set the `location` attribute: * provide the argument…

Flags: `--async`

### `describe`

Describe a fleet scope.

```bash
gcloud container hub scopes describe SCOPE
gcloud container hub scopes list
gcloud container hub scopes describe SCOPE_NAME
```

- `--location`: The location name. To set the `location` attribute: * provide the argument…

### `get-iam-policy`

Get the IAM policy for a Fleet Scope.

```bash
gcloud container hub scopes get-iam-policy SCOPE
gcloud container hub scopes get-iam-policy my-scope
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List fleet scopes in a project permitted to be viewed by the caller.

```bash
gcloud container hub scopes list
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `list-memberships`

List memberships bound to a fleet scope.

```bash
gcloud container hub scopes list-memberships SCOPE
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `remove-iam-policy-binding`  ⚠️ write

Remove IAM policy binding of a Fleet Scope.

```bash
gcloud container hub scopes remove-iam-policy-binding SCOPE --member --role
gcloud container hub scopes remove-iam-policy-binding my-scope --member='user:test-user@gmail.com' --role='roles/gkehub.scopeUser'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.

### `update`  ⚠️ write

Update a scope.

```bash
gcloud container hub scopes update SCOPE
gcloud container hub scopes list
gcloud container hub scopes update SCOPE_NAME
```

- `--location`: The location name. To set the `location` attribute: * provide the argument…

Flags: `--default-upgrade-soaking`, `--reset-upstream-scope`, `--upgrade-selector`, `--upstream-scope` (+8 more: `--help`)
