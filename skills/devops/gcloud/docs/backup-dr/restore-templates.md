# `gcloud backup-dr restore-templates`

Manage Cloud Backup and DR Restore Templates. Back to [index](index.md).

### `create`  ⚠️ write

Create a Restore Template.

```bash
gcloud backup-dr restore-templates create RESTORE_TEMPLATE --data-source --resource-type --restore-properties
gcloud backup-dr restore-templates create my-template --location=us-central1 --resource-type="compute.googleapis.com/Instance" --data-source="projects/my-project/locations/us-central1/backupVaults/my-vault/dataSources/my-ds" --restore-properties='{"project": "my-project", "zone": "us-central1-a", "resource": {"name": "test-vm-{EXECUTION_ID}"}}'
gcloud backup-dr restore-templates create my-template --location=us-central1 --resource-type="compute.googleapis.com/Instance" --data-source="projects/my-project/locations/us-central1/backupVaults/my-vault/dataSources/my-ds" --restore-properties=path/to/restore_properties.json
```

- `--resource-type`: The type of the Google Cloud resource (e.g., compute.googleapis.com/Instance).
- `--data-source`: The full resource name of the DataSource from which backups will be selected.…
- `--restore-properties`: Defines the target environment and configuration for restoring the resource.…
- `--location`: The location of the Restore Template. To set the `location` attribute: *…

Flags: `--async`, `--description`, `--labels`, `--post-restore-cloud-run-job`, `--post-restore-timeout`, `--pre-restore-cloud-run-job`, `--pre-restore-timeout`, `--verification-cloud-run-job`, `--verification-timeout`

### `delete`  ⚠️ write

Delete a Restore Template.

```bash
gcloud backup-dr restore-templates delete RESTORE_TEMPLATE
gcloud backup-dr restore-templates delete my-template --location=us-central1
```

- `--location`: The location of the Restore Template. To set the `location` attribute: *…

Flags: `--async`, `--force`

### `describe`

Show details of the restore template.

```bash
gcloud backup-dr restore-templates describe RESTORE_TEMPLATE
gcloud backup-dr restore-templates describe my-template --location=us-central1
```

- `--location`: Location ID of the resource. To set the `location` attribute: * provide the…

### `list`

List Cloud Backup and DR restore templates.

```bash
gcloud backup-dr restore-templates list
gcloud backup-dr restore-templates list
gcloud backup-dr restore-templates list --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `run`  ⚠️ write

Run a Restore Template.

```bash
gcloud backup-dr restore-templates run RESTORE_TEMPLATE
gcloud backup-dr restore-templates run my-template --location=us-central1
gcloud backup-dr restore-templates run my-template --location=us-central1 --backup="projects/p/locations/l/backupVaults/v/dataSources/ds/backups/b"
```

- `--location`: The location of the Restore Template. To set the `location` attribute: *…
- `--backup`: The resource name of a specific Backup to restore from. If omitted, the latest…

Flags: `--async`

### `update`  ⚠️ write

Update a Restore Template.

```bash
gcloud backup-dr restore-templates update RESTORE_TEMPLATE
gcloud backup-dr restore-templates update my-template --location=us-central1 --description="Updated template"
gcloud backup-dr restore-templates update my-template --location=us-central1 --restore-properties=path/to/restore_properties.json
```

- `--location`: The location of the Restore Template. To set the `location` attribute: *…
- `--description`: Description of the restore template.
- `--restore-properties`: Defines the target environment and configuration for restoring the resource.…

Flags: `--async`, `--post-restore-cloud-run-job`, `--post-restore-timeout`, `--pre-restore-cloud-run-job`, `--pre-restore-timeout`, `--verification-cloud-run-job`, `--verification-timeout` (+3 more: `--help`)
