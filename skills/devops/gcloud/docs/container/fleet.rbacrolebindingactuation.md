# `gcloud container fleet rbacrolebindingactuation`

Manage RbacRoleBinding Actuation. Back to [index](index.md).

### `describe`

Describe the status of the RbacRoleBinding Actuation Feature in a fleet.

```bash
gcloud container fleet rbacrolebindingactuation describe
```

### `update`  ⚠️ write

Update RbacRoleBinding Actuation Feature.

```bash
gcloud container fleet rbacrolebindingactuation update (--add-allowed-custom-role \| --allowed-custom-roles \| --remove-allowed-custom-role)
```

- `--add-allowed-custom-role`: Add a single custom role to the allowed custom roles list.
- `--allowed-custom-roles`: The list of allowed custom roles that can be used in scope RBACRoleBindings.
- `--remove-allowed-custom-role`: Remove a single custom role from the allowed custom roles list.
