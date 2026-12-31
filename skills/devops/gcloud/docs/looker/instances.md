# `gcloud looker instances`

Manage Looker instances. Back to [index](index.md).

### `create`  ⚠️ write

Create a Looker instance.

```bash
gcloud looker instances create INSTANCE --edition
gcloud looker instances create my-looker-instance --region=us-central1 --edition="core-standard" --oauth-client-id='looker' --oauth-client-secret='looker' --async
```

- `--edition`: The edition of the Looker instance. _EDITION_ must be one of:…
- `--region`: The name of the Looker region of the instance. Overrides the default…
- `--oauth-client-id`: The client ID from an external OAuth application.
- `--oauth-client-secret`: The client secret from an external OAuth application.
- `--async`: Return immediately, without waiting for the operation in progress to complete.

Flags: `--accelerated-security-patch-enabled`, `--catalog-integration-opt-out`, `--class-type`, `--consumer-network`, `--deny-maintenance-period-end-date`, `--deny-maintenance-period-start-date`, `--deny-maintenance-period-time`, `--endpoint-mode`, `--fips-enabled`, `--google-auth-enabled`, `--kms-key`, `--maintenance-window-day`, `--maintenance-window-time`, `--private-ip-enabled`, `--psc-allowed-vpcs`, `--psc-enabled`, `--public-ip-enabled`, `--release-channel`, `--reserved-range`, `--workforce-auth-enabled`

### `delete`  ⚠️ write

Delete a Looker instance.

```bash
gcloud looker instances delete INSTANCE
gcloud looker instances delete my-looker-instance --async
```

- `--region`: The name of the Looker region of the instance. Overrides the default…
- `--async`: Return immediately, without waiting for the operation in progress to complete.

Flags: `--endpoint-mode`, `--force`

### `describe`

Show metadata for a Looker instance.

```bash
gcloud looker instances describe INSTANCE
gcloud looker instances describe my-looker-instance
gcloud looker instances describe my-looker-instance --format=json
```

- `--region`: The name of the Looker region of the instance. Overrides the default…

Flags: `--endpoint-mode`

### `export`

Export a Looker instance.

```bash
gcloud looker instances export INSTANCE --kms-key (--target-gcs-uri)
gcloud looker instances export my-looker-instance --target-gcs-uri='gs://bucketName/folderName'
```

- `--kms-key`: Fully qualified identifier (name) for the key.
- `--target-gcs-uri`: The path to the folder in Google Cloud Storage where the export will be…
- `--region`: The region of the instance. To set the `region` attribute: * provide the…

Flags: `--endpoint-mode`

### `import`  ⚠️ write

Import a Looker instance.

```bash
gcloud looker instances import INSTANCE (--source-gcs-uri)
gcloud looker instances import my-looker-instance --source-gcs-uri='gs://bucketName/folderName'
```

- `--source-gcs-uri`: The path to the folder in Google Cloud Storage where the import will be…
- `--region`: The region of the instance. To set the `region` attribute: * provide the…

Flags: `--endpoint-mode`

### `list`

List Looker instances.

```bash
gcloud looker instances list
gcloud looker instances list --limit=5
```

- `--region`: ID of the region or fully qualified identifier for the region. To set the…
- `--limit`: Maximum number of resources to list. The default is *unlimited*. This flag…

Flags: `--endpoint-mode`, `--filter`, `--page-size`, `--sort-by`, `--uri`

### `restart`  ⚠️ write

Restart a Looker instance.

```bash
gcloud looker instances restart INSTANCE
gcloud looker instances restart my-looker-instance --async
```

- `--region`: The name of the Looker region of the instance. Overrides the default…
- `--async`: Return immediately, without waiting for the operation in progress to complete.

Flags: `--endpoint-mode`

### `restore`  ⚠️ write

Restore a Looker instance from a backup.

```bash
gcloud looker instances restore INSTANCE --backup
gcloud looker instances restore my-looker-instance --backup="7e504e66-c389-4d8d-bca7-f710c6d96567" --region="us-central1" --async
```

- `--backup`: The ID of the backup instance in the format…
- `--region`: The name of the Looker region of the instance. Overrides the default…
- `--async`: Return immediately, without waiting for the operation in progress to complete.

Flags: `--endpoint-mode`

### `update`  ⚠️ write

Update a Looker instance.

```bash
gcloud looker instances update INSTANCE
gcloud looker instances update my-looker-instance  --maintenance-window-day=sunday --maintenance-window-time='23:00' --async
```

- `--region`: The name of the Looker region of the instance. Overrides the default…
- `--maintenance-window-day`: Day of the week for the maintenance window, in UTC time zone.…
- `--maintenance-window-time`: Hour of day for maintenance window, in UTC time zone. A valid time of day must…
- `--async`: Return immediately, without waiting for the operation in progress to complete.

Flags: `--accelerated-security-patch-enabled`, `--allowed-email-domains`, `--catalog-integration-opt-out`, `--class-type`, `--custom-domain`, `--deny-maintenance-period-end-date`, `--deny-maintenance-period-start-date`, `--deny-maintenance-period-time`, `--egress-enabled`, `--egress-fqdns`, `--endpoint-mode`, `--google-auth-enabled`, `--linked-lsp-project-number`, `--marketplace-enabled`, `--oauth-client-id`, `--oauth-client-secret`, `--periodic-export-gcs-uri`, `--periodic-export-kms-key`, `--periodic-export-start-time`, `--psc-allowed-vpcs` (+10 more: `--help`)
