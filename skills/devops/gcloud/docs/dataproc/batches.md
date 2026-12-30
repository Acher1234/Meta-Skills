# `gcloud dataproc batches`

Submit Dataproc batch jobs. Back to [index](index.md).

### `cancel`  ⚠️ write

Cancel a batch job without removing batch resources.

```bash
gcloud dataproc batches cancel BATCH
gcloud dataproc batches cancel my-batch-job --region=us-central1
```

- `--region`: Dataproc region for the batch. Each Dataproc region constitutes an independent…

### `delete`  ⚠️ write

Delete a batch job.

```bash
gcloud dataproc batches delete BATCH
gcloud dataproc batches delete my-batch-job --region=us-central1
```

- `--region`: Dataproc region for the batch. Each Dataproc region constitutes an independent…

Flags: `--async`

### `describe`

Describe a batch job.

```bash
gcloud dataproc batches describe BATCH
gcloud dataproc batches describe EXAMPLE-JOB --region=us-central1
```

- `--region`: Dataproc region for the batch. Each Dataproc region constitutes an independent…

### `list`

List batch jobs in a project.

```bash
gcloud dataproc batches list
```

- `--region`: Dataproc region to use. Each Dataproc region constitutes an independent…

Flags: `--limit`, `--page-size`, `--sort-by`

### `wait`

View the output of a batch as it runs or after it completes.

```bash
gcloud dataproc batches wait BATCH
gcloud dataproc batches list
gcloud dataproc batches wait my-batch-job --region=us-central1
```

- `--region`: Dataproc region for the batch. Each Dataproc region constitutes an independent…
