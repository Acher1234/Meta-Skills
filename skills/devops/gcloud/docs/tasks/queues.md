# `gcloud tasks queues`

Manage Cloud Tasks queues. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add IAM policy binding for a tasks queue.

```bash
gcloud tasks queues add-iam-policy-binding QUEUE --member --role
gcloud tasks queues add-iam-policy-binding my-queue --location='my-location' --member='user:test-user@gmail.com' --role='roles/editor'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--location`: The location name. To set the `location` attribute: * provide the argument…

### `create`  ⚠️ write

Create a Cloud Tasks queue.

```bash
gcloud tasks queues create QUEUE
gcloud tasks queues create my-queue --max-attempts=10 --max-retry-duration=5s --max-doublings=4 --min-backoff=1s --max-backoff=10s --max-dispatches-per-second=100 --max-concurrent-dispatches=10 --routing-override=service:abc
```

- `--location`: The location where we want to manage the queue or task. If not specified, uses…
- `--max-attempts`: The maximum number of attempts per task in the queue.
- `--max-retry-duration`: The time limit for retrying a failed task, measured from when the task was…
- `--max-doublings`: The time between retries will double maxDoublings times. A tasks retry…
- `--min-backoff`: The minimum amount of time to wait before retrying a task after it fails. Must…

Flags: `--http-header-override`, `--http-method-override`, `--http-oauth-service-account-email-override`, `--http-oauth-token-scope-override`, `--http-oidc-service-account-email-override`, `--http-oidc-token-audience-override`, `--http-uri-override`, `--log-sampling-ratio`, `--max-backoff`, `--max-concurrent-dispatches`, `--max-dispatches-per-second`, `--routing-override`

### `delete`  ⚠️ write

Delete a queue.

```bash
gcloud tasks queues delete QUEUE
gcloud tasks queues delete my-queue
```

- `--location`: The location where we want to manage the queue or task. If not specified, uses…

### `describe`

Show details about a queue.

```bash
gcloud tasks queues describe QUEUE
gcloud tasks queues describe my-queue
```

- `--location`: The location where we want to manage the queue or task. If not specified, uses…

### `get-iam-policy`

Get the IAM policy for a queue.

```bash
gcloud tasks queues get-iam-policy QUEUE
gcloud tasks queues get-iam-policy my-queue
```

- `--location`: The location name. To set the `location` attribute: * provide the argument…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List all queues.

```bash
gcloud tasks queues list
gcloud tasks queues list
```

- `--location`: The location where we want to manage the queue or task. If not specified, uses…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `pause`  ⚠️ write

Pause a queue.

```bash
gcloud tasks queues pause QUEUE
gcloud tasks queues pause my-queue
```

- `--location`: The location where we want to manage the queue or task. If not specified, uses…

### `purge`  ⚠️ write

Purge a queue by deleting all of its tasks.

```bash
gcloud tasks queues purge QUEUE
gcloud tasks queues purge my-queue
```

- `--location`: The location where we want to manage the queue or task. If not specified, uses…

### `remove-iam-policy-binding`  ⚠️ write

Remove IAM policy binding of tasks queue.

```bash
gcloud tasks queues remove-iam-policy-binding QUEUE --member --role
gcloud tasks queues remove-iam-policy-binding my-queue --location='my-location' --member='user:test-user@gmail.com' --role='roles/editor'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--location`: The location name. To set the `location` attribute: * provide the argument…

### `resume`  ⚠️ write

Request to resume a paused or disabled queue.

```bash
gcloud tasks queues resume QUEUE
gcloud tasks queues resume my-queue
```

- `--location`: The location where we want to manage the queue or task. If not specified, uses…

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a queue.

```bash
gcloud tasks queues set-iam-policy QUEUE POLICY_FILE
gcloud tasks queues set-iam-policy my-queue policy-file.json
```

- `--location`: The location name. To set the `location` attribute: * provide the argument…

### `update`  ⚠️ write

Update a Cloud Tasks queue.

```bash
gcloud tasks queues update QUEUE
gcloud tasks queues update my-queue --clear-max-attempts --clear-max-retry-duration --clear-max-doublings --clear-min-backoff --clear-max-backoff --clear-max-dispatches-per-second --clear-max-concurrent-dispatches --clear-routing-override
```

- `--location`: The location where we want to manage the queue or task. If not specified, uses…
- `--clear-max-attempts`: Clear the field corresponding to `--max-attempts`.
- `--clear-max-retry-duration`: Clear the field corresponding to `--max-retry-duration`.
- `--clear-max-doublings`: Clear the field corresponding to `--max-doublings`.
- `--clear-min-backoff`: Clear the field corresponding to `--min-backoff`.

Flags: `--http-header-override`, `--http-method-override`, `--http-oauth-service-account-email-override`, `--http-oauth-token-scope-override`, `--http-oidc-service-account-email-override`, `--http-oidc-token-audience-override`, `--http-uri-override`, `--log-sampling-ratio`, `--max-attempts`, `--max-backoff`, `--max-concurrent-dispatches`, `--max-dispatches-per-second`, `--max-doublings`, `--max-retry-duration`, `--min-backoff`, `--routing-override` (+12 more: `--help`)
