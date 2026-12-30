# `gcloud scheduler jobs`

Manage Cloud Scheduler jobs. Back to [index](index.md).

### `delete`  ⚠️ write

Delete a job.

```bash
gcloud scheduler jobs delete JOB
gcloud scheduler jobs delete my-job
```

- `--location`: The location of the job. By default, uses the location of the current…

### `describe`

Show details about a job.

```bash
gcloud scheduler jobs describe JOB
gcloud scheduler jobs describe my-job
```

- `--location`: The location of the job. By default, uses the location of the current…

### `list`

List jobs.

```bash
gcloud scheduler jobs list
gcloud scheduler jobs list
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `pause`  ⚠️ write

Pause the execution of a job.

```bash
gcloud scheduler jobs pause JOB
gcloud scheduler jobs pause my-job
```

- `--location`: The location of the job. By default, uses the location of the current…

### `resume`  ⚠️ write

Resume execution of a paused job.

```bash
gcloud scheduler jobs resume JOB
gcloud scheduler jobs resume my-job
```

- `--location`: The location of the job. By default, uses the location of the current…

### `run`  ⚠️ write

Trigger an on-demand execution of a job.

```bash
gcloud scheduler jobs run JOB
gcloud scheduler jobs run my-job
```

- `--location`: The location of the job. By default, uses the location of the current…
