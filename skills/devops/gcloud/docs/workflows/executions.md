# `gcloud workflows executions`

Manage your Cloud Workflow execution resources. Back to [index](index.md).

### `cancel`  ⚠️ write

Cancel a workflow execution.

```bash
gcloud workflows executions cancel EXECUTION
gcloud workflows executions cancel my-workflow-execution-ID --workflow=my-workflow
```

- `--location`: The Cloud location for the execution. Alternatively, set the property…
- `--workflow`: The Cloud Workflow for the execution. To set the `workflow` attribute: *…

### `describe`

Show metadata for a workflow execution.

```bash
gcloud workflows executions describe EXECUTION
gcloud workflows executions describe my-workflow-execution-ID --workflow=my-workflow
```

- `--location`: The Cloud location for the execution. Alternatively, set the property…
- `--workflow`: The Cloud Workflow for the execution. To set the `workflow` attribute: *…

### `describe-last`

Show metadata for the last cached workflow execution.

```bash
gcloud workflows executions describe-last
gcloud workflows executions describe-last
```

### `list`

List workflow executions.

```bash
gcloud workflows executions list WORKFLOW
gcloud workflows executions list my-workflow
```

- `--location`: The Cloud location for the workflow. Alternatively, set the property…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `wait`

Wait for an execution to complete.

```bash
gcloud workflows executions wait EXECUTION
gcloud workflows executions wait my-workflow-execution-ID --workflow=my-workflow
```

- `--location`: Cloud location for the execution. Alternatively, set the property…
- `--workflow`: Workflow for the execution. To set the `workflow` attribute: * provide the…

### `wait-last`

Wait for the last cached workflow execution to complete.

```bash
gcloud workflows executions wait-last
gcloud workflows executions wait-last
```
