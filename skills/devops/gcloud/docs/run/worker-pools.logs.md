# `gcloud run worker-pools logs`

Read logs for Cloud Run worker pools. Back to [index](index.md).

### `read`

Read logs for a Cloud Run worker pool.

```bash
gcloud run worker-pools logs read WORKER_POOL
gcloud run worker-pools logs read my-worker-pool
gcloud run worker-pools logs read my-worker-pool --log-filter="severity>=ERROR"
```

- `--region`: Region in which the resource can be found. Alternatively, set the property…
- `--log-filter`: Filter expression that specifies the log entries to return. Detailed…

Flags: `--freshness`, `--limit`, `--order`

### `tail`

Tail logs for a Cloud Run worker pool.

```bash
gcloud run worker-pools logs tail WORKER_POOL
gcloud run worker-pools logs tail my-worker-pool
gcloud run worker-pools logs tail my-worker-pool --log-filter="severity>=ERROR"
```

- `--region`: Region in which the resource can be found. Alternatively, set the property…
- `--log-filter`: Filter expression that specifies the log entries to return. Detailed…
