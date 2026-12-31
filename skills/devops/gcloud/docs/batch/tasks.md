# `gcloud batch tasks`

Manage Batch task resources. Back to [index](index.md).

### `describe`

Show details of a task.

```bash
gcloud batch tasks describe TASK
```

- `--location`: Google Cloud location for the task. To set the `location` attribute: * provide…

Flags: `--job`, `--task-group`

### `list`

List tasks for a specified Batch job.

```bash
gcloud batch tasks list --job
```

- `--job`: ID of the job or fully qualified identifier for the job. To set the `job`…
- `--location`: Google Cloud location for the job. To set the `location` attribute: * provide…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`
