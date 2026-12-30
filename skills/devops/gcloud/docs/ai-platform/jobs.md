# `gcloud ai-platform jobs`

AI Platform Jobs commands. Back to [index](index.md).

### `cancel`  ⚠️ write

Cancel a running AI Platform job.

```bash
gcloud ai-platform jobs cancel JOB
```

### `describe`

Describe an AI Platform job.

```bash
gcloud ai-platform jobs describe JOB
```

Flags: `--summarize`

### `list`

List existing AI Platform jobs.

```bash
gcloud ai-platform jobs list
gcloud ai-platform jobs list
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `stream-logs`  ⚠️ write

Show logs from a running AI Platform job.

```bash
gcloud ai-platform jobs stream-logs JOB
gcloud ai-platform jobs stream-logs my-job
```

Flags: `--allow-multiline-logs`, `--polling-interval`, `--task-name`

### `update`  ⚠️ write

Update an AI Platform job.

```bash
gcloud ai-platform jobs update JOB
gcloud ai-platform jobs update my-job --clear-labels
```

- `--clear-labels`: Remove all labels. If `--update-labels` is also specified then…

Flags:  (+2 more: `--help`)
