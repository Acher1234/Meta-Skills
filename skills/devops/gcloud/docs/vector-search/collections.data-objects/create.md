# `gcloud vector-search collections data-objects`

Manage Vector Search data objects. Back to [collections.data-objects](../collections.data-objects.md).

### `create`  ⚠️ write

Create a data object.

```bash
gcloud vector-search collections data-objects create DATA_OBJECT
gcloud vector-search collections data-objects create my-do-1 --collection=my-collection --location=us-central1 --data='{"director":"Frank Darabont","genre":"Drama","title":"The Shawshank Redemption","year":1994}' --vectors='{"genre_embedding":{"dense":{"values":[0.4,0.5,0.6,0.7]}},"plot_embedding":{"dense":{"values":[0.1,0.2,0.3]}},"sparse_embedding":{"sparse":{"indices":[1,5,10],"values":[0.1,0.5,0.21]}}}' --project=my-project
```

- `--location`: The location id of the dataObject resource. To set the `location` attribute: *…
- `--collection`: The collection id of the dataObject resource. To set the `collection`…
- `--data`: The data of the dataObject.
- `--vectors`: The vectors of the dataObject. *KEY*::: Sets `KEY` value. *VALUE*::: Sets…

Flags: `--etag`
