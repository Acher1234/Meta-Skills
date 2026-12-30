# `gcloud backup-dr restore-verification-plan-associations`

Manage Backup and DR Restore Verification Plan Associations. Back to [index](index.md).

### `create`  ⚠️ write

Create a new restore verification plan association.

```bash
gcloud backup-dr restore-verification-plan-associations create RESTORE_VERIFICATION_PLAN_ASSOCIATION --resource-type --restore-template
gcloud backup-dr restore-verification-plan-associations create sample-association --restore-verification-plan=sample-plan --project=sample-project --location=us-central1 --resource-type=compute.googleapis.com/Instance --restore-template=projects/sample-project/locations/us-central1/restoreTemplates/sample-template
```

- `--resource-type`: Type of the Google Cloud resource to associate. For example: *…
- `--restore-template`: ID of the Restore Template or fully qualified identifier for the Restore…
- `--location`: The location of the Restore Verification Plan Association. To set the…
- `--restore-verification-plan`: The ID of the Restore Verification Plan. To set the…

Flags: `--async`, `--description`, `--labels`

### `delete`  ⚠️ write

Delete the specified restore verification plan association.

```bash
gcloud backup-dr restore-verification-plan-associations delete RESTORE_VERIFICATION_PLAN_ASSOCIATION
gcloud backup-dr restore-verification-plan-associations delete sample-association --restore-verification-plan=sample-plan --project=sample-project --location=us-central1
```

- `--location`: The location of the Restore Verification Plan Association. To set the…
- `--restore-verification-plan`: The ID of the Restore Verification Plan. To set the…

Flags: `--async`

### `describe`

Show details of the restore verification plan association.

```bash
gcloud backup-dr restore-verification-plan-associations describe RESTORE_VERIFICATION_PLAN_ASSOCIATION
gcloud backup-dr restore-verification-plan-associations describe my-association --restore-verification-plan=my-plan --location=us-central1
```

- `--location`: Location ID of the resource. To set the `location` attribute: * provide the…
- `--restore-verification-plan`: The ID of the Restore Verification Plan. To set the…

### `list`

List Backup and DR restore verification plan associations.

```bash
gcloud backup-dr restore-verification-plan-associations list
gcloud backup-dr restore-verification-plan-associations list --restore-verification-plan=my-plan --location=us-central1
```

- `--location`: Location ID of the resource. To set the `location` attribute: * provide the…
- `--restore-verification-plan`: ID of the restore_verification_plan or fully qualified identifier for the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `trigger-restore-verification`  ⚠️ write

Trigger a restore verification for an association.

```bash
gcloud backup-dr restore-verification-plan-associations trigger-restore-verification RESTORE_VERIFICATION_PLAN_ASSOCIATION
gcloud backup-dr restore-verification-plan-associations trigger-restore-verification sample-association --restore-verification-plan=sample-plan --project=sample-project --location=us-central1
```

- `--location`: The location of the Restore Verification Plan Association. To set the…
- `--restore-verification-plan`: The ID of the Restore Verification Plan. To set the…

Flags: `--async`
