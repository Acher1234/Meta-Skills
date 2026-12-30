# `gcloud vector-search collections data-objects`

Manage Vector Search data objects. Back to [collections.data-objects](../collections.data-objects.md).

### `search`

Search data objects from a Vector Search collection.

```bash
gcloud vector-search collections data-objects search --collection --location
gcloud vector-search collections data-objects search --collection=my-collection --location=us-central1 --text-search-text="test" --text-search-data-fields="text_field" --top-k=10
gcloud vector-search collections data-objects search --collection=my-collection --location=us-central1 --semantic-search-text="sci-fi" --semantic-search-field="plot_embedding" --semantic-task-type="retrieval-query" --top-k=5
```

- `--location`: Location of the collection.
- `--collection`: The collection to search data objects from.
- `--text-search-text`: The query text for text search.
- `--text-search-data-fields`: The data field names to search.
- `--top-k`: The number of nearest neighbors to return. Default is 10.

Flags: `--dense-scann-target-recall`, `--distance-metric`, `--json-filter`, `--output-data-fields`, `--output-metadata-fields`, `--output-vector-fields`, `--semantic-search-field`, `--semantic-search-text`, `--semantic-task-type`, `--use-index`, `--use-knn`, `--vector-from-file`, `--vector-search-field`
