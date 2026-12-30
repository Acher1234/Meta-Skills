# `gcloud metastore services`

Manage Dataproc Metastore services. Back to [services](../services.md).

### `delete`  ⚠️ write

Delete one or more Dataproc Metastore services.

```bash
gcloud metastore services delete SERVICES …
gcloud metastore services delete my-metastore-service --location=us-central1
gcloud metastore services delete service-1 service-2 --location=us-central1
```

- `--location`: Location to which the services belongs. To set the `location` attribute: *…

Flags: `--async`
