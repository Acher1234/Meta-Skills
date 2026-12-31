# `gcloud dataproc jobs`

Submit and manage Dataproc jobs. Back to [index](index.md).

### `delete`  ⚠️ write

Delete the record of an inactive job.

```bash
gcloud dataproc jobs delete JOB
```

- `--region`: Dataproc region for the job. Each Dataproc region constitutes an independent…

### `describe`

View the details of a job.

```bash
gcloud dataproc jobs describe JOB
```

- `--region`: Dataproc region for the job. Each Dataproc region constitutes an independent…

### `get-iam-policy`

Get IAM policy for a job.

```bash
gcloud dataproc jobs get-iam-policy JOB
```

- `--region`: Dataproc region for the job. Each Dataproc region constitutes an independent…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `kill`  ⚠️ write

Kill an active job.

```bash
gcloud dataproc jobs kill JOB
```

- `--region`: Dataproc region for the job. Each Dataproc region constitutes an independent…

Flags: `--async`

### `list`

List jobs in a project.

```bash
gcloud dataproc jobs list
```

- `--region`: Dataproc region to use. Each Dataproc region constitutes an independent…

Flags: `--cluster`, `--filter`, `--limit`, `--page-size`, `--sort-by`, `--state-filter`

### `set-iam-policy`  ⚠️ write

Set IAM policy for a job.

```bash
gcloud dataproc jobs set-iam-policy JOB POLICY_FILE
gcloud dataproc jobs set-iam-policy example-job policy.json
```

- `--region`: Dataproc region for the job. Each Dataproc region constitutes an independent…

### `update`  ⚠️ write

Update the labels for a job.

```bash
gcloud dataproc jobs update JOB
```

- `--region`: Dataproc region for the job. Each Dataproc region constitutes an independent…

Flags:  (+3 more: `--help`)

### `wait`

View the output of a job as it runs or after it completes.

```bash
gcloud dataproc jobs wait JOB
```

- `--region`: Dataproc region for the job. Each Dataproc region constitutes an independent…
