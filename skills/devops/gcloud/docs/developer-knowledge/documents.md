# `gcloud developer-knowledge documents`

Explore and search Developer Knowledge documents. Back to [index](index.md).

### `describe`

Retrieve a single document with its full Markdown content.

```bash
gcloud developer-knowledge documents describe NAME
gcloud developer-knowledge documents describe documents/docs.cloud.google.com/storage/docs/creating-buckets
gcloud developer-knowledge documents describe documents/docs.cloud.google.com/storage/docs/creating-buckets --view=basic
```

- `--view`: Specify which fields of the document are included in the response. _VIEW_ must…

### `search-chunks`

Search for developer knowledge across Google's developer documentation.

```bash
gcloud developer-knowledge documents search-chunks --query
gcloud developer-knowledge documents search-chunks --query="How to create a Cloud Storage bucket?"
gcloud developer-knowledge documents search-chunks --query="Cloud Functions deployment" --query-filter='data_source = "docs.cloud.google.com"'
```

- `--query`: Raw query string provided by the user, such as "How to create a Cloud Storage…
- `--query-filter`: Apply a strict filter to the search results. Supported filter fields:…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`
