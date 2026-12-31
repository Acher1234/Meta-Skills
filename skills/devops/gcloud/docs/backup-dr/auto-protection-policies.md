# `gcloud backup-dr auto-protection-policies`

Manage Backup and DR AutoProtectionPolicies. Back to [index](index.md).

### `create`  ⚠️ write

Create a Backup and DR AutoProtectionPolicy.

```bash
gcloud backup-dr auto-protection-policies create AUTO_PROTECTION_POLICY --backup-plan-details --criteria
gcloud backup-dr auto-protection-policies create my-policy --location=us-central1 --criteria=key=environment,values=prod --description="My Policy" --backup-plan-details="resource-type=compute.googleapis.com/Instance,backup-plan=projects/my-proj/locations/us-central1/backupPlans/my-plan"
```

- `--criteria`: Criteria of the policy in format key=KEY,values=VALUE.
- `--backup-plan-details`: Backup plan details in format resource-type=VALUE,backup-plan=VALUE. This flag…
- `--location`: The location of the AutoProtectionPolicy. To set the `location` attribute: *…
- `--description`: Description for the policy.

Flags: `--async`

### `delete`  ⚠️ write

Delete a Backup and DR AutoProtectionPolicy.

```bash
gcloud backup-dr auto-protection-policies delete AUTO_PROTECTION_POLICY
gcloud backup-dr auto-protection-policies delete my-policy --location=us-central1
```

- `--location`: Location ID of the resource. To set the `location` attribute: * provide the…

Flags: `--async`

### `describe`

Describe a Backup and DR AutoProtectionPolicy.

```bash
gcloud backup-dr auto-protection-policies describe AUTO_PROTECTION_POLICY
gcloud backup-dr auto-protection-policies describe my-policy --location=us-central1
```

- `--location`: Location ID of the resource. To set the `location` attribute: * provide the…

### `list`

List Backup and DR AutoProtectionPolicies.

```bash
gcloud backup-dr auto-protection-policies list
gcloud backup-dr auto-protection-policies list
gcloud backup-dr auto-protection-policies list --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `update`  ⚠️ write

Update a Backup and DR AutoProtectionPolicy.

```bash
gcloud backup-dr auto-protection-policies update AUTO_PROTECTION_POLICY
gcloud backup-dr auto-protection-policies update my-policy --location=us-central1 --description="Updated Policy"
```

- `--location`: The location of the AutoProtectionPolicy. To set the `location` attribute: *…
- `--description`: Description for the policy.

Flags: `--async`, `--backup-plan-details`, `--criteria`
