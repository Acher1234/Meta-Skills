# `gcloud container hub memberships bindings`

Membership Bindings for permissions. Back to [index](index.md).

### `create`  ⚠️ write

Create a Membership Binding.

```bash
gcloud container hub memberships bindings create BINDING
```

- `--location`: Location for the binding. To set the `location` attribute: * provide the…

Flags: `--labels`, `--membership`, `--scope`

### `delete`  ⚠️ write

Delete a Membership Binding.

```bash
gcloud container hub memberships bindings delete BINDING
```

- `--location`: Location for the binding. To set the `location` attribute: * provide the…

Flags: `--membership`

### `describe`

Show Membership-Binding info.

```bash
gcloud container hub memberships bindings describe BINDING
```

- `--location`: Location for the binding. To set the `location` attribute: * provide the…

Flags: `--membership`

### `list`

List Bindings in a Membership.

```bash
gcloud container hub memberships bindings list --membership
```

- `--membership`: Name of the Membership to list Bindings from.
- `--location`: Name of the Membership location to list Bindings from.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update the Binding in a Membership.

```bash
gcloud container hub memberships bindings update BINDING
```

- `--location`: Location for the binding. To set the `location` attribute: * provide the…

Flags: `--membership`, `--scope` (+3 more: `--help`)
