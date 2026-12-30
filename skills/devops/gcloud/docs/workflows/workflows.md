# `gcloud workflows`

Manage your Cloud Workflows resources. Back to [index](index.md).

### `delete`  ⚠️ write

Delete a workflow.

```bash
gcloud workflows delete WORKFLOW
gcloud workflows delete my-workflow
gcloud workflows delete my-workflow --async
```

- `--location`: The Cloud location for the workflow. Alternatively, set the property…
- `--async`: Return immediately, without waiting for the operation in progress to complete.

### `deploy`  ⚠️ write

Create or update a workflow.

```bash
gcloud workflows deploy WORKFLOW
gcloud workflows deploy my-workflow --source=myWorkflow.yaml
gcloud workflows deploy my-workflow --source=myWorkflow.yaml --async
```

- `--location`: Cloud location for the workflow. Alternatively, set the property…
- `--source`: Location of a workflow source code to deploy. Required on first deployment.…
- `--async`: Return immediately, without waiting for the operation in progress to complete.

Flags: `--call-log-level`, `--description`, `--env-vars-file`, `--execution-history-level`, `--labels`, `--service-account`, `--set-env-vars`, `--tags` (+3 more: `--help`)

### `describe`

Show metadata for a workflow.

```bash
gcloud workflows describe WORKFLOW
gcloud workflows describe my-workflow `--revision-id=000001-dc1`
```

- `--location`: The Cloud location for the workflow. Alternatively, set the property…
- `--revision-id`: The revision ID of the workflow to describe.

### `execute`  ⚠️ write

Execute a workflow.

```bash
gcloud workflows execute WORKFLOW
gcloud workflows execute my-workflow --data=my-data
```

- `--location`: The Cloud location for the workflow. Alternatively, set the property…
- `--data`: JSON string with data that will be passed to the workflow as an argument.

Flags: `--call-log-level`, `--disable-concurrency-quota-overflow-buffering`, `--execution-history-level`, `--labels`

### `list`

List workflows.

```bash
gcloud workflows list
gcloud workflows list
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `run`

Execute a workflow and wait for the execution to complete.

```bash
gcloud workflows run WORKFLOW
gcloud workflows run my-workflow `--data=my-data`
gcloud workflows run my-workflow `--data=my-data` `--labels=foo=bar,baz=qux`
```

- `--location`: Cloud location for the workflow. Alternatively, set the property…
- `--data`: JSON string with data that will be passed to the workflow as an argument.
- `--labels`: List of label KEY=VALUE pairs to add. Keys must start with a lowercase…

Flags: `--call-log-level`, `--disable-concurrency-quota-overflow-buffering`, `--execution-history-level`
