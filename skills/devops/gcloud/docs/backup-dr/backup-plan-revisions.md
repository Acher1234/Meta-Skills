# `gcloud backup-dr backup-plan-revisions`

View Backup and DR backup plan revisions. Back to [index](index.md).

### `describe`

Show details of the backup plan revision.

```bash
gcloud backup-dr backup-plan-revisions describe BACKUP_PLAN_REVISION
gcloud backup-dr backup-plan-revisions describe BACKUP_PLAN_REVISION
```

- `--location`: Location ID of the resource. To set the `location` attribute: * provide the…

Flags: `--backup-plan`

### `list`

List backup plan revisions.

```bash
gcloud backup-dr backup-plan-revisions list
gcloud backup-dr backup-plan-revisions list
gcloud backup-dr backup-plan-revisions list --backup-plan=my-backup-plan
```

- `--location`: Location ID of the resource. To set the `location` attribute: * provide the…
- `--backup-plan`: ID of the backup_plan or fully qualified identifier for the backup_plan. To…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
