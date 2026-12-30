# `gcloud run worker-pools revisions`

View and manage your Cloud Run WorkerPools revisions. Back to [index](index.md).

### `delete`  ⚠️ write

Delete a worker pool revision.

```bash
gcloud run worker-pools revisions delete WORKER_POOL_REVISION
gcloud run worker-pools revisions delete rev1 --region=us-central1 --worker-pool=worker1
```

- `--region`: The Cloud region for the WorkerPoolRevision. Overrides the default…
- `--worker-pool`: WorkerPool for the WorkerPoolRevision. To set the `worker-pool` attribute: *…

Flags: `--async`, `--endpoint-mode`

### `describe`

Obtain details about a given worker pool revision.

```bash
gcloud run worker-pools revisions describe WORKER_POOL_REVISION
gcloud run worker-pools revisions describe rev.1 --region=us-central1
```

- `--region`: Region in which the resource can be found. Alternatively, set the property…

Flags: `--endpoint-mode`

### `list`

List available worker pool revisions.

```bash
gcloud run worker-pools revisions list
gcloud run worker-pools revisions list --worker-pool=foo
```

- `--region`: Region in which the resource can be found. Alternatively, set the property…
- `--worker-pool`: Limit matched revisions to the given worker.

Flags: `--endpoint-mode`, `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
