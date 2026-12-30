# `gcloud backup-dr auto-protection-bindings`

Manage Backup and DR auto protection bindings. Back to [index](index.md).

### `create`  ⚠️ write

Create a Backup and DR auto-protection binding.

```bash
gcloud backup-dr auto-protection-bindings create AUTO_PROTECTION_POLICY_BINDING --scope
gcloud backup-dr auto-protection-bindings create my-binding-id --auto-protection-policy=my-auto-protection-policy --location=us-central1 --scope=projects/my-project
```

- `--scope`: The scope of the binding (e.g. projects/foo).
- `--location`: Location ID of the resource. To set the `location` attribute: * provide the…
- `--auto-protection-policy`: The ID of the AutoProtectionPolicy. To set the `auto-protection-policy`…

Flags: `--async`, `--description`

### `delete`  ⚠️ write

Delete a Backup and DR auto-protection policy binding.

```bash
gcloud backup-dr auto-protection-bindings delete AUTO_PROTECTION_POLICY_BINDING
gcloud backup-dr auto-protection-bindings delete my-binding-id --auto-protection-policy=my-auto-protection-policy --location=us-central1
```

- `--location`: Location ID of the resource. To set the `location` attribute: * provide the…
- `--auto-protection-policy`: The ID of the AutoProtectionPolicy. To set the `auto_protection_policy`…

Flags: `--async`, `--endpoint-mode`

### `describe`

Describe a Backup and DR auto-protection binding.

```bash
gcloud backup-dr auto-protection-bindings describe AUTO_PROTECTION_POLICY_BINDING
gcloud backup-dr auto-protection-bindings describe my-binding-id --auto-protection-policy=my-auto-protection-policy --location=us-central1
```

- `--location`: Location ID of the resource. To set the `location` attribute: * provide the…
- `--auto-protection-policy`: The ID of the AutoProtectionPolicy. To set the `auto-protection-policy`…

### `list`

List Backup and DR auto-protection bindings.

```bash
gcloud backup-dr auto-protection-bindings list --auto-protection-policy
gcloud backup-dr auto-protection-bindings list --auto-protection-policy=my-auto-protection-policy --location=us-central1
```

- `--auto-protection-policy`: ID of the auto_protection_policy or fully qualified identifier for the…
- `--location`: Location ID of the resource. To set the `location` attribute: * provide the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`
