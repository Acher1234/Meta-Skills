# `gcloud container fleet policycontroller`

Manage Policy Controller Feature. Back to [index](index.md).

### `describe`

Describe Policy Controller feature.

```bash
gcloud container fleet policycontroller describe
```

- `--location`: Location for the memberships. To set the `location` attribute: * provide the…

Flags: `--all-memberships`, `--memberships`

### `detach`  ⚠️ write

Detach Policy Controller Feature.

```bash
gcloud container fleet policycontroller detach
```

- `--location`: Location for the memberships. To set the `location` attribute: * provide the…

Flags: `--all-memberships`, `--memberships`

### `disable`  ⚠️ write

Disable (Uninstall) Policy Controller.

```bash
gcloud container fleet policycontroller disable
```

- `--location`: Location for the memberships. To set the `location` attribute: * provide the…

Flags: `--all-memberships`, `--fleet-default-member-config`, `--memberships`

### `enable`  ⚠️ write

Enable Policy Controller Feature.

```bash
gcloud container fleet policycontroller enable
```

- `--location`: Location for the memberships. To set the `location` attribute: * provide the…

Flags: `--all-memberships`, `--audit-interval`, `--constraint-violation-limit`, `--exemptable-namespaces`, `--fleet-default-member-config`, `--log-denies`, `--memberships`, `--monitoring`, `--mutation`, `--referential-rules`, `--version` (+8 more: `--help`)

### `suspend`  ⚠️ write

Suspend Policy Controller Feature.

```bash
gcloud container fleet policycontroller suspend
```

- `--location`: Location for the memberships. To set the `location` attribute: * provide the…

Flags: `--all-memberships`, `--memberships`

### `update`  ⚠️ write

Updates the configuration of Policy Controller Feature.

```bash
gcloud container fleet policycontroller update
```

- `--location`: Location for the memberships. To set the `location` attribute: * provide the…

Flags: `--all-memberships`, `--audit-interval`, `--constraint-violation-limit`, `--exemptable-namespaces`, `--log-denies`, `--memberships`, `--monitoring`, `--mutation`, `--origin`, `--referential-rules`, `--version` (+5 more: `--help`)
