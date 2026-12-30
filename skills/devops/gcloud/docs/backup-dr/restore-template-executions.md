# `gcloud backup-dr restore-template-executions`

Manage Cloud Backup and DR Restore Template Executions. Back to [index](index.md).

### `describe`

Show details of the restore template execution.

```bash
gcloud backup-dr restore-template-executions describe RESTORE_TEMPLATE_EXECUTION
gcloud backup-dr restore-template-executions describe my-exec --restore-template=my-template --location=us-central1
```

- `--location`: Location ID of the resource. To set the `location` attribute: * provide the…
- `--restore-template`: The ID of the Restore Template. To set the `restore-template` attribute: *…

### `list`

List Cloud Backup and DR restore template executions.

```bash
gcloud backup-dr restore-template-executions list
gcloud backup-dr restore-template-executions list --restore-template=my-template --location=us-central1
```

- `--location`: Location ID of the resource. To set the `location` attribute: * provide the…
- `--restore-template`: ID of the restore_template or fully qualified identifier for the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `trigger-restore-cleanup`  ⚠️ write

Trigger restore cleanup for a restore template execution.

```bash
gcloud backup-dr restore-template-executions trigger-restore-cleanup RESTORE_TEMPLATE_EXECUTION
gcloud backup-dr restore-template-executions trigger-restore-cleanup my-exec --restore-template=my-template --location=us-central1
```

- `--location`: The location of the Restore Template Execution. To set the `location`…
- `--restore-template`: The ID of the Restore Template. To set the `restore-template` attribute: *…

Flags: `--async`
