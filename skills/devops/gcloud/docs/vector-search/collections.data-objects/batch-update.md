# `gcloud vector-search collections data-objects`

Manage Vector Search data objects. Back to [collections.data-objects](../collections.data-objects.md).

### `batch-update`  ⚠️ write

Update a batch of data objects.

```bash
gcloud vector-search collections data-objects batch-update --collection --requests
gcloud vector-search collections data-objects batch-update --collection=my-collection --location=us-central1 --requests='[{"dataObject":{"name":"projects/my-project/locations/us-central1/collections/my-collection/dataObjects/my-do-b1","data":{"genre":"Thriller"}},"updateMask":"data.genre"},{"dataObject":{"name":"projects/my-project/locations/us-central1/collections/my-collection/dataObjects/my-do-b2","data":{"director":"Different Director"}},"updateMask":"data.director"}]' --project=my-project
```

- `--collection`: ID of the collection or fully qualified identifier for the collection. To set…
- `--requests`: Required, The request message specifying the resources to update. A maximum of…
- `--location`: The location id of the collection resource. To set the `location` attribute: *…
