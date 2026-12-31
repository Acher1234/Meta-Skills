# `gcloud vector-search collections data-objects`

Manage Vector Search data objects. Back to [collections.data-objects](../collections.data-objects.md).

### `update`  ⚠️ write

Update a data object.

```bash
gcloud vector-search collections data-objects update DATA_OBJECT
gcloud vector-search collections data-objects update my-do-1 --collection=my-collection --location=us-central1 --data='{"year":1995}' --project=my-project
```

- `--location`: The location id of the dataObject resource. To set the `location` attribute: *…
- `--collection`: The collection id of the dataObject resource. To set the `collection`…
- `--data`: The data of the dataObject.

Flags: `--etag`, `--vectors` (+3 more: `--help`)
