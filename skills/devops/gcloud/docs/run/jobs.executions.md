# `gcloud run jobs executions`

View and manage your Cloud Run jobs executions. Back to [index](index.md).

### `cancel`  ⚠️ write

Cancel an execution.

```bash
gcloud run jobs executions cancel EXECUTION
gcloud run jobs executions cancel my-execution
```

- `--region`: Region in which the resource can be found. Alternatively, set the property…

Flags: `--async`, `--endpoint-mode`

### `delete`  ⚠️ write

Delete an execution.

```bash
gcloud run jobs executions delete EXECUTION
gcloud run jobs executions delete my-execution
```

- `--region`: Region in which the resource can be found. Alternatively, set the property…

Flags: `--async`, `--endpoint-mode`

### `describe`

Obtain details about executions.

```bash
gcloud run jobs executions describe EXECUTION
gcloud run jobs executions describe my-execution
```

- `--region`: Region in which the resource can be found. Alternatively, set the property…

Flags: `--endpoint-mode`

### `describe-latest`

Obtain details about the latest execution of a job.

```bash
gcloud run jobs executions describe-latest --job
gcloud run jobs executions describe-latest --job=my-job
```

- `--job`: ID of the Job or fully qualified identifier for the Job. To set the `jobs`…
- `--region`: Region in which the resource can be found. Alternatively, set the property…

Flags: `--endpoint-mode`

### `list`

List executions.

```bash
gcloud run jobs executions list
gcloud run jobs executions list
```

- `--region`: Region in which the resource can be found. Alternatively, set the property…

Flags: `--endpoint-mode`, `--filter`, `--job`, `--limit`, `--page-size`, `--sort-by`, `--uri`
