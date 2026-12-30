# `gcloud vector-search collections data-objects`

Manage Vector Search data objects. Back to [collections.data-objects](../collections.data-objects.md).

### `query`

Query data objects from a Vector Search collection.

```bash
gcloud vector-search collections data-objects query --collection --location
gcloud vector-search collections data-objects query --collection=my-collection --location=us-central1 --limit=10 --json-filter='{"some_field": {"$eq": "some_value"}}'
```

- `--location`: Location of the collection.
- `--collection`: The collection to query data objects from.
- `--limit`: Maximum number of resources to list. The default is *unlimited*. This flag…
- `--json-filter`: A filter expression in JSON format to apply to the query, e.g. ```'{"genre":…

Flags: `--filter`, `--output-data-fields`, `--output-metadata-fields`, `--output-vector-fields`, `--page-size`, `--sort-by`, `--uri`
