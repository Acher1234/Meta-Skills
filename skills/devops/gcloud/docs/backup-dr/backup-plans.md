# `gcloud backup-dr backup-plans`

Manage Backup and DR backup plans. Back to [index](index.md).

### `create`  ⚠️ write

Creates a new Backup Plan.

```bash
gcloud backup-dr backup-plans create BACKUP_PLAN --backup-vault --resource-type
gcloud backup-dr backup-plans create sample-backup-plan --project=sample-project --location=us-central1 --resource-type 'compute.<UNIVERSE_DOMAIN>/Instance' --backup-vault <BACKUP-VAULT> --backup-rule <BACKUP-RULE> --backup-rule <BACKUP-RULE>
gcloud backup-dr backup-plans create sample-filestore-backup-plan --project=sample-project --location=us-central1 --resource-type 'file.<UNIVERSE_DOMAIN>/Instance' --backup-vault <BACKUP-VAULT> --backup-rule <BACKUP-RULE>
```

- `--resource-type`: Type of resource to which the backup plan should be applied. For example: *…
- `--backup-vault`: ID of the Backup Vault or fully qualified identifier for the Backup Vault. To…
- `--location`: The location of the Backup Plan. To set the `location` attribute: * provide…
- `--backup-rule`: Backup rule that defines parameters for when and how a backup is created. This…

Flags: `--async`, `--compute-instance-properties`, `--description`, `--disk-properties`, `--labels`, `--log-retention-days`, `--max-custom-on-demand-retention-days`

### `delete`  ⚠️ write

Deletes a Backup Plan.

```bash
gcloud backup-dr backup-plans delete BACKUP_PLAN
gcloud backup-dr backup-plans delete sample-backup-plan --project=sample-project --location=us-central1
```

- `--location`: The location of the Backup Plan. To set the `location` attribute: * provide…

Flags: `--async`

### `describe`

Show details of the backup plan.

```bash
gcloud backup-dr backup-plans describe BACKUP_PLAN
gcloud backup-dr backup-plans describe BACKUP_PLAN
```

- `--location`: Location ID of the resource. To set the `location` attribute: * provide the…

### `list`

List backup plans in the project.

```bash
gcloud backup-dr backup-plans list
gcloud backup-dr backup-plans list
gcloud backup-dr backup-plans list --location=my-location
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a specific backup plan.

```bash
gcloud backup-dr backup-plans update BACKUP_PLAN
gcloud backup-dr backup-plans update sample-backup-plan --project=sample-project --location=us-central1 --backup-rule <BACKUP-RULE> --backup-rule <BACKUP-RULE> --description "This is a sample backup plan"
gcloud backup-dr backup-plans update sample-backup-plan --project=sample-project --location=us-central1 --add-backup-rule <BACKUP-RULE> --add-backup-rule <BACKUP-RULE>
```

- `--location`: The location of the Backup Plan. To set the `location` attribute: * provide…
- `--backup-rule`: Full definition of an existing backup rule with updated values. The existing…
- `--description`: Provide a description of the backup plan, such as specific use cases and…
- `--add-backup-rule`: Parameters of backup rule to be added to the Backup Plan. This flag can be…

Flags: `--async`, `--backup-rules-from-file`, `--compute-instance-properties`, `--disk-properties`, `--log-retention-days`, `--max-custom-on-demand-retention-days` (+1 more: `--help`)
