# `gcloud vector-search collections data-objects`

Manage Vector Search data objects. Back to [collections.data-objects](../collections.data-objects.md).

### `aggregate`  ⚠️ write

Aggregate data objects.

```bash
gcloud vector-search collections data-objects aggregate --aggregation-method --collection --location
gcloud vector-search collections data-objects aggregate --collection=my-collection --location=us-central1 --aggregation-method=count --project=my-project
```

- `--location`: Location of the collection.
- `--collection`: The collection to aggregate data objects from.
- `--aggregation-method`: The aggregation method to apply to the query. _AGGREGATION_METHOD_ must be…

Flags: `--json-filter`
