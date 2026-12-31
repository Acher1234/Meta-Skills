# `gcloud oracle-database cloud-exadata-infrastructures`

Manage Cloud Exadata Infrastructure resources. Back to [index](index.md).

### `configure-exascale`  ⚠️ write

Configure Exascale Storage for a Cloud Exadata Infrastructure.

```bash
gcloud oracle-database cloud-exadata-infrastructures configure-exascale CLOUD_EXADATA_INFRASTRUCTURE --total-storage-size-gb
gcloud oracle-database cloud-exadata-infrastructures configure-exascale my-instance --location=us-east4 --total-storage-size-gb=1000
```

- `--total-storage-size-gb`: The total storage to be allocated to Exascale in GBs.
- `--location`: The location id of the cloudExadataInfrastructure resource. To set the…

Flags: `--async`, `--request-id`, `--total-vm-storage-size-gb`

### `create`  ⚠️ write

Create a new ExadataInfrastructure.

```bash
gcloud oracle-database cloud-exadata-infrastructures create CLOUD_EXADATA_INFRASTRUCTURE
gcloud oracle-database cloud-exadata-infrastructures create my-instance --location=us-east4 --display-name="my instance" \
```

- `--location`: The location id of the cloudExadataInfrastructure resource. To set the…
- `--display-name`: User friendly name for this resource.

Flags: `--async`, `--gcp-oracle-zone`, `--labels`, `--maintenance-window-custom-action-timeout-mins`, `--maintenance-window-days-of-week`, `--maintenance-window-hours-of-day`, `--maintenance-window-is-custom-action-timeout-enabled`, `--maintenance-window-lead-time-week`, `--maintenance-window-months`, `--maintenance-window-patching-mode`, `--maintenance-window-preference`, `--maintenance-window-weeks-of-month`, `--properties-compute-count`, `--properties-customer-contacts`, `--properties-database-server-type`, `--properties-shape`, `--properties-storage-count`, `--properties-storage-server-type`, `--properties-total-storage-size-gb`, `--request-id`

### `delete`  ⚠️ write

Delete an ExadataInfrastructure.

```bash
gcloud oracle-database cloud-exadata-infrastructures delete CLOUD_EXADATA_INFRASTRUCTURE
gcloud oracle-database cloud-exadata-infrastructures delete my-instance --location=us-east4
```

- `--location`: The location id of the cloudExadataInfrastructure resource. To set the…

Flags: `--async`, `--force`, `--request-id`

### `describe`

Get details of a ExadataInfrastructure.

```bash
gcloud oracle-database cloud-exadata-infrastructures describe CLOUD_EXADATA_INFRASTRUCTURE
gcloud oracle-database cloud-exadata-infrastructures describe my-instance --location=us-east4
```

- `--location`: The location id of the cloudExadataInfrastructure resource. To set the…

### `list`

List all ExadataInfrastructures.

```bash
gcloud oracle-database cloud-exadata-infrastructures list --location
gcloud oracle-database cloud-exadata-infrastructures list --location=us-east4
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update labels of an ExadataInfrastructure.

```bash
gcloud oracle-database cloud-exadata-infrastructures update CLOUD_EXADATA_INFRASTRUCTURE
gcloud oracle-database cloud-exadata-infrastructures update my-instance --location=us-east4 --update-labels=env=prod,team=oasis
gcloud oracle-database cloud-exadata-infrastructures update my-instance --location=us-east4 --remove-labels=team
```

- `--location`: The location id of the cloudExadataInfrastructure resource. To set the…
- `--update-labels`: Update labels value or add key value pair. Labels or tags associated with the…
- `--remove-labels`: Remove existing value from map labels. Sets `remove_labels` value. :::…

Flags: `--async`, `--labels`, `--request-id` (+1 more: `--help`)
