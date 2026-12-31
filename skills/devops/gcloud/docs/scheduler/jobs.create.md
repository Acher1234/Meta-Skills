# `gcloud scheduler jobs create`

Create Cloud Scheduler jobs for various types of targets. Back to [index](index.md).

### `app-engine`  ⚠️ write

Create a Cloud Scheduler job with an App Engine target.

```bash
gcloud scheduler jobs create app-engine JOB --schedule
gcloud scheduler jobs create app-engine my-job --schedule="0 */3 * * *" --relative-url="/cron-handler"
```

- `--schedule`: Schedule on which the job will be executed. As a general rule, execution `n +…
- `--location`: The location of the job. By default, uses the location of the current…
- `--relative-url`: Relative URL to use for the request (beginning with "/").

Flags: `--attempt-deadline`, `--description`, `--headers`, `--http-method`, `--max-backoff`, `--max-doublings`, `--max-retry-attempts`, `--max-retry-duration`, `--message-body`, `--message-body-from-file`, `--min-backoff`, `--service`, `--time-zone`, `--version`

### `http`  ⚠️ write

Create a Cloud Scheduler job that triggers an action via HTTP.

```bash
gcloud scheduler jobs create http JOB --schedule --uri
gcloud scheduler jobs create http my-job --schedule="0 */3 * * *" --uri="http://example.com/path" --http-method=GET
```

- `--schedule`: Schedule on which the job will be executed. As a general rule, execution `n +…
- `--uri`: The full URI path that the request will be sent to. This string must begin…
- `--location`: The location of the job. By default, uses the location of the current…
- `--http-method`: HTTP method to use for the request. _HTTP_METHOD_ must be one of: *delete*,…

Flags: `--attempt-deadline`, `--description`, `--headers`, `--max-backoff`, `--max-doublings`, `--max-retry-attempts`, `--max-retry-duration`, `--message-body`, `--message-body-from-file`, `--min-backoff`, `--oauth-service-account-email`, `--oauth-token-scope`, `--oidc-service-account-email`, `--oidc-token-audience`, `--time-zone`

### `pubsub`  ⚠️ write

Create a Cloud Scheduler job with a Pub/Sub target.

```bash
gcloud scheduler jobs create pubsub JOB --schedule --topic
gcloud scheduler jobs create pubsub my-job --schedule="0 */3 * * *" --topic=cron-topic --message-body="Hello"
```

- `--schedule`: Schedule on which the job will be executed. As a general rule, execution `n +…
- `--topic`: Name of the Google Cloud Pub/Sub topic to publish to when the job runs.
- `--location`: The location of the job. By default, uses the location of the current…
- `--message-body`: Body of the message.

Flags: `--attributes`, `--description`, `--max-backoff`, `--max-doublings`, `--max-retry-attempts`, `--max-retry-duration`, `--message-body-from-file`, `--min-backoff`, `--time-zone`
