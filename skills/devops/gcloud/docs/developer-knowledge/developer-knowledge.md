# `gcloud developer-knowledge`

Manage Developer Knowledge resources and query knowledge base. Back to [index](index.md).

### `answer-query`  ⚠️ write

Answer a natural language query using grounded generation.

```bash
gcloud developer-knowledge answer-query --query
gcloud developer-knowledge answer-query --query="What is the difference between a global and regional load balancer?"
gcloud developer-knowledge answer-query --query="How do I deploy a Cloud Run function?" --query-filter='data_source = "docs.cloud.google.com"'
```

- `--query`: Query to answer. Maximum length is 2,000 characters.
- `--query-filter`: Apply a strict filter to the search results used to ground the answer.…
