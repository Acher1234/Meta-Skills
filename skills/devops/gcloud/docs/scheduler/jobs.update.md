# `gcloud scheduler jobs update`

Update Cloud Scheduler jobs for various types of targets. Back to [index](index.md).

### `app-engine`  ⚠️ write

Update a Cloud Scheduler job with an App Engine target.

```bash
gcloud scheduler jobs update app-engine JOB
gcloud scheduler jobs update app-engine my-job --max-retry-attempts=2
```

- `--location`: The location of the job. By default, uses the location of the current…
- `--max-retry-attempts`: Number of times to retry the request if it fails or times out. Must be in…

Flags: `--attempt-deadline`, `--description`, `--http-method`, `--max-backoff`, `--max-doublings`, `--max-retry-duration`, `--message-body`, `--message-body-from-file`, `--min-backoff`, `--relative-url`, `--schedule`, `--service`, `--time-zone`, `--version` (+12 more: `--help`)

### `http`  ⚠️ write

Update a Cloud Scheduler job that triggers an action via HTTP.

```bash
gcloud scheduler jobs update http JOB
gcloud scheduler jobs update http my-job --max-retry-attempts=2
```

- `--location`: The location of the job. By default, uses the location of the current…
- `--max-retry-attempts`: Number of times to retry the request if it fails or times out. Must be in…

Flags: `--attempt-deadline`, `--description`, `--http-method`, `--max-backoff`, `--max-doublings`, `--max-retry-duration`, `--message-body`, `--message-body-from-file`, `--min-backoff`, `--oauth-service-account-email`, `--oauth-token-scope`, `--oidc-service-account-email`, `--oidc-token-audience`, `--schedule`, `--time-zone`, `--uri` (+11 more: `--help`)

### `pubsub`  ⚠️ write

Update a Cloud Scheduler job with a Pub/Sub target.

```bash
gcloud scheduler jobs update pubsub JOB
gcloud scheduler jobs update pubsub my-job --max-retry-attempts=2
```

- `--location`: The location of the job. By default, uses the location of the current…
- `--max-retry-attempts`: Number of times to retry the request if it fails or times out. Must be in…

Flags: `--description`, `--max-backoff`, `--max-doublings`, `--max-retry-duration`, `--message-body`, `--message-body-from-file`, `--min-backoff`, `--schedule`, `--time-zone`, `--topic` (+9 more: `--help`)
