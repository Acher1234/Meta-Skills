# `gcloud lustre instances`

Manage Lustre instance resources. Back to [index](index.md).

### `create`  ⚠️ write

Creates a Managed Lustre instance.

```bash
gcloud lustre instances create INSTANCE --capacity-gib --filesystem --network
gcloud lustre instances create my-instance --capacity-gib=18000 --location=us-central1-a --network=projects/my-project/global/networks/default --filesystem=lustrefs --per-unit-storage-throughput=1000
```

- `--capacity-gib`: The storage capacity of the instance in gibibytes (GiB). Allowed values depend…
- `--network`: ID of the network or fully qualified identifier for the network. To set the…
- `--filesystem`: The filesystem name for this instance. This name is used by client-side tools,…
- `--region`: The region id of the resourcePolicy resource. To set the `region` attribute: *…
- `--location`: For resources [instance, kms-key, placement-policy], provides fallback value…

Flags: `--access-rules`, `--async`, `--default-squash-gid`, `--default-squash-mode`, `--default-squash-uid`, `--description`, `--dynamic-tier-options-mode`, `--gke-support-enabled`, `--key-ring`, `--kms-key`, `--labels`, `--maintenance-policy-exclusion-window`, `--maintenance-policy-weekly-windows`, `--per-unit-storage-throughput`, `--placement-policy`, `--request-id`, `--target-version`

### `delete`  ⚠️ write

Deletes a Managed Lustre instance.

```bash
gcloud lustre instances delete INSTANCE
gcloud lustre instances delete my-instance --location=us-central1-a
```

- `--location`: The location id of the instance resource. To set the `location` attribute: *…

Flags: `--async`, `--force`, `--request-id`

### `describe`

Gets details of a single Managed Lustre instance.

```bash
gcloud lustre instances describe INSTANCE
gcloud lustre instances describe my-instance --location=us-central1-a
```

- `--location`: The location id of the instance resource. To set the `location` attribute: *…

### `export-data`  ⚠️ write

Exports data from a Managed Lustre instance to Cloud Storage.

```bash
gcloud lustre instances export-data INSTANCE --gcs-path-uri
gcloud lustre instances export-data my-instance --location=us-central1-a --gcs-path-uri=gs://my-bucket/ --lustre-path='/path/to/lustre/dir'
```

- `--gcs-path-uri`: The URI to a Cloud Storage bucket, or a path within a bucket, using the format…
- `--location`: The location id of the instance resource. To set the `location` attribute: *…
- `--lustre-path`: The root directory path to the Managed Lustre file system. Must start with…

Flags: `--async`, `--request-id`, `--service-account`

### `import-data`  ⚠️ write

Imports data from Cloud Storage to a Managed Lustre instance.

```bash
gcloud lustre instances import-data INSTANCE --gcs-path-uri
gcloud lustre instances import-data my-instance --location=us-central1-a --gcs-path-uri=gs://my-bucket/ --lustre-path='/path/to/lustre/dir'
```

- `--gcs-path-uri`: The URI to a Cloud Storage bucket, or a path within a bucket, using the format…
- `--location`: The location id of the instance resource. To set the `location` attribute: *…
- `--lustre-path`: The root directory path to the Managed Lustre file system. Must start with…

Flags: `--async`, `--request-id`, `--service-account`

### `list`

Lists Managed Lustre instances.

```bash
gcloud lustre instances list --location
gcloud lustre instances list --location=us-central1-a
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `reschedule-maintenance`  ⚠️ write

Reschedules a planned maintenance window for a Managed Lustre instance.

```bash
gcloud lustre instances reschedule-maintenance INSTANCE --reschedule-type
gcloud lustre instances reschedule-maintenance my-instance --location=us-central1-a --reschedule-type=immediate
gcloud lustre instances reschedule-maintenance my-instance --location=us-central1-a --reschedule-type=next-available-window
```

- `--reschedule-type`: The type of rescheduling. _RESCHEDULE_TYPE_ must be one of: *by-time*:::…
- `--location`: The location id of the instance resource. To set the `location` attribute: *…

Flags: `--async`, `--request-id`, `--reschedule-schedule-time`

### `update`  ⚠️ write

Updates the parameters of a single Managed Lustre instance.

```bash
gcloud lustre instances update INSTANCE
gcloud lustre instances update my-instance --location=us-central1-a --description="<updated description>"
```

- `--region`: The region id of the resourcePolicy resource. To set the `region` attribute: *…
- `--location`: For resources [instance, placement-policy], provides fallback value for…
- `--description`: A user-readable description of the instance.

Flags: `--access-rules`, `--async`, `--capacity-gib`, `--default-squash-gid`, `--default-squash-mode`, `--default-squash-uid`, `--gke-support-enabled`, `--labels`, `--maintenance-policy-exclusion-window`, `--maintenance-policy-weekly-windows`, `--per-unit-storage-throughput`, `--placement-policy`, `--request-id`, `--target-version` (+15 more: `--help`)
