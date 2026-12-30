# `gcloud storage batch-operations bucket-operations`

Manage Cloud Storage batch operations bucket operations. Back to [index](index.md).

### `describe`

Describe a bucket operation for a batch operation job.

```bash
gcloud storage batch-operations bucket-operations describe BUCKET_OPERATION
gcloud storage batch-operations bucket-operations describe bo-1 --job=my-job
gcloud storage batch-operations bucket-operations describe projects/my-project/locations/global/jobs/my-job/bucketOperations/bo-1
```

- `--job`: Batch Job ID for the bucket-operation. To set the `job` attribute: * provide…

### `list`

List bucket operations for a batch operation job.

```bash
gcloud storage batch-operations bucket-operations list --job
gcloud storage batch-operations bucket-operations list --job=my-job
gcloud storage batch-operations bucket-operations list --job=my-job --buckets=my-bucket
```

- `--job`: ID of the batch-job or fully qualified identifier for the batch-job. To set…
- `--buckets`: If provided, only show operations for buckets in the list.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`
