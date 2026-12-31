# `gcloud metastore services`

Manage Dataproc Metastore services. Back to [services](../services.md).

### `alter-metadata-resource-location`  ⚠️ write

Alter metadata resource location.

```bash
gcloud metastore services alter-metadata-resource-location SERVICE --location-uri --resource-name
gcloud metastore services alter-metadata-resource-location my-metastore-service --location=us-central1 --resource_name=databases/my-db --location_uri=gs://destination_bucket/destination_object
```

- `--location-uri`: The new location URI for the metadata resource.
- `--resource-name`: The relative metadata resource name in the following format.…
- `--location`: The location of the Dataproc Metastore service. If not specified, will use…

Flags: `--async`
