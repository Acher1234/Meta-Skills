# `gcloud backup-dr restore-verification-plans`

Manage Backup and DR Restore Verification Plans. Back to [index](index.md).

### `create`  ⚠️ write

Create a Restore Verification Plan.

```bash
gcloud backup-dr restore-verification-plans create RESTORE_VERIFICATION_PLAN --schedule
gcloud backup-dr restore-verification-plans create sample-plan --location=us-central1 --schedule="0 1 * * *" --time-zone="America/New_York"
```

- `--schedule`: Cron schedule for the restore verification plan.
- `--location`: The location of the Restore Verification Plan. To set the `location`…
- `--time-zone`: Time zone for the schedule (e.g., America/New_York).

Flags: `--async`, `--description`, `--failure-cleanup-delay`, `--labels`, `--skip-failure-cleanup`, `--skip-success-cleanup`, `--success-cleanup-delay`

### `delete`  ⚠️ write

Delete a Restore Verification Plan.

```bash
gcloud backup-dr restore-verification-plans delete RESTORE_VERIFICATION_PLAN
gcloud backup-dr restore-verification-plans delete sample-plan --location=us-central1
```

- `--location`: The location of the Restore Verification Plan. To set the `location`…

Flags: `--async`, `--force`

### `describe`

Describe a restore verification plan.

```bash
gcloud backup-dr restore-verification-plans describe RESTORE_VERIFICATION_PLAN
gcloud backup-dr restore-verification-plans describe sample-plan --location=us-central1
```

- `--location`: Location ID of the resource. To set the `location` attribute: * provide the…

### `list`

List restore verification plans in a project.

```bash
gcloud backup-dr restore-verification-plans list
gcloud backup-dr restore-verification-plans list
gcloud backup-dr restore-verification-plans list --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
