# `gcloud vector-search collections data-objects`

Manage Vector Search data objects. Back to [collections.data-objects](../collections.data-objects.md).

### `batch-search`  ⚠️ write

Batch search data objects from a Vector Search collection.

```bash
gcloud vector-search collections data-objects batch-search --collection --location --searches-from-file
gcloud vector-search collections data-objects batch-search --collection=my-collection --location=us-central1 --searches-from-file=searches.json
```

- `--location`: Location of the collection.
- `--collection`: The collection to batch search data objects from.
- `--searches-from-file`: Path to a JSON file containing a list of searches. Each element in list should…

Flags: `--combine-output-data-fields`, `--combine-output-metadata-fields`, `--combine-output-vector-fields`, `--combine-top-k`, `--rrf-weights`
