# `gcloud run services logs`

Read logs for Cloud Run services. Back to [index](index.md).

### `read`

Read logs for a Cloud Run service.

```bash
gcloud run services logs read SERVICE
gcloud run services logs read my-service
gcloud run services logs read my-service --log-filter="severity>=ERROR"
```

- `--region`: Region in which the resource can be found. Alternatively, set the property…
- `--log-filter`: Filter expression that specifies the log entries to return. Detailed…

Flags: `--freshness`, `--limit`, `--order`
