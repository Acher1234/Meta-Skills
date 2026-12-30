# `gcloud vector-search collections data-objects`

Manage Vector Search data objects. Back to [collections.data-objects](../collections.data-objects.md).

### `batch-create`  ⚠️ write

Create a batch of data objects.

```bash
gcloud vector-search collections data-objects batch-create --collection --requests
gcloud vector-search collections data-objects batch-create --collection=my-collection --location=us-central1 --requests='[{"parent":"projects/my-project/locations/us-central1/collections/my-collection","dataObjectId":"my-do-b1","dataObject":{"data":{"title":"Batched Movie 1"},"vectors":{"plot_embedding":{"dense":{"values":[0.1,0.8,0.3]}}}}}, {"parent":"projects/my-project/locations/us-central1/collections/my-collection","dataObjectId":"my-do-b2","dataObject":{"data":{"title":"Batched Movie 2"},"vectors":{"plot_embedding":{"dense":{"values":[0.4,0.5,0.6]}}}}}]' --project=my-project
```

- `--collection`: ID of the collection or fully qualified identifier for the collection. To set…
- `--requests`: Required, The request message specifying the resources to create. A maximum of…
- `--location`: The location id of the collection resource. To set the `location` attribute: *…
