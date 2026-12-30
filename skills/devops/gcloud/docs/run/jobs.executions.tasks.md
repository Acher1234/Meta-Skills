# `gcloud run jobs executions tasks`

View and manage your Cloud Run jobs tasks. Back to [index](index.md).

### `describe`

Obtain details about tasks.

```bash
gcloud run jobs executions tasks describe TASK
gcloud run jobs executions tasks describe my-task
```

- `--region`: Region in which the resource can be found. Alternatively, set the property…

Flags: `--endpoint-mode`

### `list`

List tasks.

```bash
gcloud run jobs executions tasks list --execution
gcloud run jobs executions tasks list --execution=my-execution
```

- `--execution`: ID of the Execution or fully qualified identifier for the Execution. To set…
- `--region`: Region in which the resource can be found. Alternatively, set the property…

Flags: `--abandoned`, `--cancelled`, `--completed`, `--endpoint-mode`, `--failed`, `--filter`, `--limit`, `--page-size`, `--pending`, `--running`, `--sort-by`, `--started`, `--succeeded`, `--uri` (+2 more: `--help`)
