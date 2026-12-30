# `gcloud storage batch-operations jobs`

Manage Cloud Storage batch operations jobs. Back to [index](index.md).

### `cancel`  ⚠️ write

Cancel a batch-operations job.

```bash
gcloud storage batch-operations jobs cancel BATCH_JOB
gcloud storage batch-operations jobs cancel my-job --location=us-central1
gcloud storage batch-operations jobs cancel projects/my-project/locations/us-central1/jobs/my-job
```

### `create`  ⚠️ write

Create a new batch operation job.

```bash
gcloud storage batch-operations jobs create BATCH_JOB (--put-metadata \| --rewrite-object \| --set-object-acls-from-file)
gcloud storage batch-operations jobs create my-dry-run-job --bucket=my-bucket --manifest-location=gs://my-bucket/manifest.csv --delete-object --dry-run
gcloud storage batch-operations jobs create my-job --bucket=my-bucket --manifest-location=gs://my-bucket/manifest.csv --delete-object
```

- `--put-metadata`: Sets object metadata. To set how content should be displayed, specify the the…
- `--rewrite-object`: Rewrites object and the specified metadata. Currently only supports rewriting…
- `--set-object-acls-from-file`: Path to a local YAML or JSON file containing object ACL updates. The file must…
- `--bucket`: Bucket containing the objects that the batch job will operate on.
- `--manifest-location`: An absolute path to the manifest source file in a Google Cloud Storage bucket.…

Flags: `--bucket-filters`, `--bucket-list`, `--delete-object`, `--description`, `--dry-run`, `--dry-run-job-id`, `--enable-permanent-object-deletion`, `--included-object-prefixes`, `--insights-dataset-config`, `--log-action-states`, `--log-actions`, `--object-filters`, `--put-object-event-based-hold`, `--put-object-temporary-hold`, `--target-locations`, `--target-project`, `--target-snapshot-time` (+4 more: `--help`)

### `delete`  ⚠️ write

Delete a batch-operations job.

```bash
gcloud storage batch-operations jobs delete BATCH_JOB
gcloud storage batch-operations jobs delete my-job --location=us-central1
gcloud storage batch-operations jobs delete projects/my-project/locations/us-central1/jobs/my-job
```

### `describe`

Describe a batch-operations job.

```bash
gcloud storage batch-operations jobs describe BATCH_JOB
gcloud storage batch-operations jobs describe my-job
gcloud storage batch-operations jobs describe projects/my-project/locations/global/jobs/my-job
```

### `list`

List batch-operations jobs.

```bash
gcloud storage batch-operations jobs list
gcloud storage batch-operations jobs list
gcloud storage batch-operations jobs list --filter="dry_run=false"
```

- `--filter`: Apply a Boolean filter _EXPRESSION_ to each resource item to be listed. If the…

Flags: `--limit`, `--page-size`, `--sort-by`
