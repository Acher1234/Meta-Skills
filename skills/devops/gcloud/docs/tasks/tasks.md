# `gcloud tasks`

Manage Cloud Tasks queues and tasks. Back to [index](index.md).

### `batch-create`  ⚠️ write

Create multiple tasks from a file in a single batch operation.

```bash
gcloud tasks batch-create --queue --tasks-from-file
gcloud tasks batch-create --queue=my-queue --tasks-from-file=tasks.yaml
```

- `--queue`: The queue the tasks belong to.
- `--tasks-from-file`: Path to a JSON or YAML file containing a list of tasks to create, or - to read…
- `--location`: The location where we want to manage the queue or task. If not specified, uses…

Flags: `--dry-run`, `--failed-tasks-file`

### `buffer`  ⚠️ write

Buffers a task into a queue.

```bash
gcloud tasks buffer --location --queue
gcloud tasks buffer --queue=my-queue --location=us-central1
```

- `--location`: The location where the queue exists.
- `--queue`: The queue the task belongs to.

Flags: `--task-id`

### `create-app-engine-task`  ⚠️ write

Create and add a task that targets App Engine.

```bash
gcloud tasks create-app-engine-task [TASK_ID] --queue
gcloud tasks create-app-engine-task --queue=my-queue --relative-uri=/handler-path my-task
```

- `--queue`: The queue the task belongs to.
- `--location`: The location where we want to manage the queue or task. If not specified, uses…
- `--relative-uri`: The relative URI of the request. Must begin with "/" and must be a valid HTTP…

Flags: `--body-content`, `--body-file`, `--header`, `--max-attempts`, `--max-backoff`, `--max-doublings`, `--max-retry-duration`, `--method`, `--min-backoff`, `--routing`, `--schedule-time`

### `create-http-task`  ⚠️ write

Create and add a task that targets a HTTP endpoint.

```bash
gcloud tasks create-http-task [TASK_ID] --queue --url
gcloud tasks create-http-task --queue=my-queue --url=http://example.com/handler-path my-task
```

- `--queue`: The queue the task belongs to.
- `--url`: The full URL path that the request will be sent to. This string must begin…
- `--location`: The location where we want to manage the queue or task. If not specified, uses…

Flags: `--body-content`, `--body-file`, `--header`, `--max-attempts`, `--max-backoff`, `--max-doublings`, `--max-retry-duration`, `--method`, `--min-backoff`, `--oauth-service-account-email`, `--oauth-token-scope`, `--oidc-service-account-email`, `--oidc-token-audience`, `--schedule-time`

### `delete`  ⚠️ write

Delete a task or multiple tasks from a queue.

```bash
gcloud tasks delete [TASK …]
gcloud tasks delete --queue=my-queue my-task
gcloud tasks delete --queue=my-queue task1 task2 task3
```

- `--location`: The location where we want to manage the queue or task. If not specified, uses…
- `--queue`: The queue the task belongs to.

Flags: `--failed-tasks-file`, `--tasks-from-file`

### `describe`

Show details about a task.

```bash
gcloud tasks describe TASK
gcloud tasks describe --queue=my-queue my-task
```

- `--location`: The location where we want to manage the queue or task. If not specified, uses…
- `--queue`: The queue the task belongs to.

Flags: `--response-view`

### `list`

List tasks.

```bash
gcloud tasks list --queue
gcloud tasks list --queue=my-queue
```

- `--queue`: The queue the tasks belong to.
- `--location`: The location where we want to manage the queue or task. If not specified, uses…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `run`  ⚠️ write

Force a task to run now.

```bash
gcloud tasks run TASK
gcloud tasks run --queue=my-queue my-task
```

- `--location`: The location where we want to manage the queue or task. If not specified, uses…
- `--queue`: The queue the task belongs to.
