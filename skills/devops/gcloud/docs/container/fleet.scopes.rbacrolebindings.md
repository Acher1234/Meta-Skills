# `gcloud container fleet scopes rbacrolebindings`

Fleet scope RBAC RoleBindings for permissions. Back to [index](index.md).

### `create`  ⚠️ write

Create an RBAC RoleBinding.

```bash
gcloud container fleet scopes rbacrolebindings create NAME (--custom-role \| --role) (--group \| --user)
```

- `--custom-role`: Custom role to assign to principal.
- `--group`: Group for the RoleBinding.
- `--role`: Predefined role to assign to principal (admin, edit, view). _ROLE_ must be one…
- `--user`: User for the RoleBinding.
- `--location`: Location for the rbacrolebinding. To set the `location` attribute: * provide…

Flags: `--labels`, `--scope`

### `delete`  ⚠️ write

Delete a fleet scope RBAC RoleBinding.

```bash
gcloud container fleet scopes rbacrolebindings delete NAME
```

- `--location`: Location for the rbacrolebinding. To set the `location` attribute: * provide…

Flags: `--scope`

### `describe`

Show fleet scope RBAC RoleBinding information.

```bash
gcloud container fleet scopes rbacrolebindings describe NAME
```

- `--location`: Location for the rbacrolebinding. To set the `location` attribute: * provide…

Flags: `--scope`

### `list`

List RBAC RoleBindings in a fleet scope.

```bash
gcloud container fleet scopes rbacrolebindings list --scope
```

- `--scope`: Name of the fleet scope to list RBAC RoleBindings from.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a fleet scope RBAC RoleBinding.

```bash
gcloud container fleet scopes rbacrolebindings update NAME
```

- `--location`: Location for the rbacrolebinding. To set the `location` attribute: * provide…

Flags: `--custom-role`, `--group`, `--role`, `--scope`, `--user` (+3 more: `--help`)
