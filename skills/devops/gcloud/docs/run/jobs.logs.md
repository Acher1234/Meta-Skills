# `gcloud run jobs logs`

Read logs for Cloud Run jobs. Back to [index](index.md).

### `read`

Read logs for Cloud Run jobs.

```bash
gcloud run jobs logs read JOB
gcloud run jobs logs read my-job
gcloud run jobs logs read my-job --log-filter="severity>=ERROR"
```

- `--region`: Region in which the resource can be found. Alternatively, set the property…
- `--log-filter`: Filter expression that specifies the log entries to return. Detailed…

Flags: `--freshness`, `--limit`, `--order`
