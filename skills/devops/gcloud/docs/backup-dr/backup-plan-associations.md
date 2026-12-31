# `gcloud backup-dr backup-plan-associations`

Manage Backup and DR backup plan associations. Back to [index](index.md).

### `create`  ⚠️ write

Create a new backup plan association.

```bash
gcloud backup-dr backup-plan-associations create BACKUP_PLAN_ASSOCIATION --backup-plan --resource --resource-type
gcloud backup-dr backup-plan-associations create sample-bpa --project=sample-project --location=us-central1 --backup-plan=sample-backup-plan --resource=sample-resource-uri
```

- `--resource-type`: Type of resource to which the backup plan should be applied. For example: *…
- `--backup-plan`: ID of the Backup Plan or fully qualified identifier for the Backup Plan. To…
- `--resource`: The resource to which the backup plan is to be applied. E.g.,…
- `--location`: The location of the Backup Plan Association. To set the `location` attribute:…

Flags: `--async`, `--workload-project`

### `delete`  ⚠️ write

Delete the specified backup plan association.

```bash
gcloud backup-dr backup-plan-associations delete BACKUP_PLAN_ASSOCIATION
gcloud backup-dr backup-plan-associations delete sample-bpa --project=sample-project --location=us-central1
```

- `--location`: The location of the Backup Plan Association. To set the `location` attribute:…

Flags: `--async`, `--workload-project`

### `describe`

Show details of the backup plan association.

```bash
gcloud backup-dr backup-plan-associations describe BACKUP_PLAN_ASSOCIATION
gcloud backup-dr backup-plan-associations describe BACKUP_PLAN_ASSOCIATION
```

- `--location`: Location ID of the resource. To set the `location` attribute: * provide the…

### `fetch-for-resource-type`

Fetch Backup Plan Associations for a given resource type and location.

```bash
gcloud backup-dr backup-plan-associations fetch-for-resource-type RESOURCE_TYPE --location
gcloud backup-dr backup-plan-associations fetch-for-resource-type sqladmin.googleapis.com/Instance --location="us-central1"
```

- `--location`: Location for which backup plan associations should be fetched.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `list`

List Backup and DR backup plan associations.

```bash
gcloud backup-dr backup-plan-associations list
gcloud backup-dr backup-plan-associations list
gcloud backup-dr backup-plan-associations list --location=my-location
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `trigger-backup`  ⚠️ write

Create an on-demand backup for a resource.

```bash
gcloud backup-dr backup-plan-associations trigger-backup BACKUP_PLAN_ASSOCIATION
gcloud backup-dr backup-plan-associations trigger-backup sample-bpa --project=sample-project --location=us-central1 --backup-rule-id=sample-backup-rule
```

- `--location`: The location of the Backup Plan Association. To set the `location` attribute:…
- `--backup-rule-id`: Name of an existing backup rule to use for creating an on-demand backup.

Flags: `--async`, `--custom-retention-days`, `--labels`, `--workload-project`

### `update`  ⚠️ write

Update a specific backup plan within a backup plan association.

```bash
gcloud backup-dr backup-plan-associations update BACKUP_PLAN_ASSOCIATION --backup-plan
gcloud backup-dr backup-plan-associations update sample-bpa --project=sample-project --location=us-central1 --backup-plan=sample-backup-plan
gcloud backup-dr backup-plan-associations update sample-bpa-uri --backup-plan=sample-backup-plan-uri
```

- `--backup-plan`: ID of the Backup Plan or fully qualified identifier for the Backup Plan. To…
- `--location`: The location of the Backup Plan Association. To set the `location` attribute:…

Flags: `--async`, `--workload-project`
