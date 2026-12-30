# `gcloud healthcare consent-stores`

Manage Cloud Healthcare API consent stores. Back to [consent-stores](../consent-stores.md).

### `check-data-access`  ⚠️ write

Check the consent for a particular data ID.

```bash
gcloud healthcare consent-stores check-data-access CONSENT_STORE --data-id
gcloud healthcare consent-stores check-data-access test-consent-store --data-id=test-data-id --request-attributes=organization=admins,use_case=research --dataset=test-dataset
```

- `--data-id`: The unique identifier of the data to check access for.
- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…
- `--request-attributes`: Comma-separated list of request attributes associated with this access…
- `--dataset`: Cloud Healthcare dataset. To set the `dataset` attribute: * provide the…
