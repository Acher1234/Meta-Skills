# `gcloud healthcare consent-stores`

Manage Cloud Healthcare API consent stores. Back to [consent-stores](../consent-stores.md).

### `query-accessible-data`  ⚠️ write

Queries all accessible data IDs.

```bash
gcloud healthcare consent-stores query-accessible-data CONSENT_STORE --gcs-uri
gcloud healthcare consent-stores query-accessible-data test-consent-store --gcs-uri=gs://test-bucket/folder --request-attributes=organization=admins,use_case=research --resource-attributes=anonymity=identified --dataset=test-dataset
```

- `--gcs-uri`: The Cloud Storage destination for the result file. The Cloud Healthcare API…
- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…
- `--request-attributes`: Comma-separated list of request attributes associated with this access…
- `--resource-attributes`: Comma-separated list of resources attributes associated with the type of data…
- `--dataset`: Cloud Healthcare dataset. To set the `dataset` attribute: * provide the…

Flags: `--async`
