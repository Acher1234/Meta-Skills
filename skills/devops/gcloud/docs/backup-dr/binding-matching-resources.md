# `gcloud backup-dr binding-matching-resources`

Manage Backup and DR binding matching resources. Back to [index](index.md).

### `list`

List Backup and DR binding matching resources.

```bash
gcloud backup-dr binding-matching-resources list --auto-protection-policy-binding
gcloud backup-dr binding-matching-resources list --auto-protection-policy-binding=my-binding --location=us-central1 --auto-protection-policy=my-policy
```

- `--auto-protection-policy-binding`: ID of the auto_protection_policy_binding or fully qualified identifier for the…
- `--location`: Location ID of the resource. To set the `location` attribute: * provide the…
- `--auto-protection-policy`: The ID of the AutoProtectionPolicy. To set the `auto-protection-policy`…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`
