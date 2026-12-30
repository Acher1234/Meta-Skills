# `gcloud healthcare consent-stores`

Manage Cloud Healthcare API consent stores. Back to [consent-stores](../consent-stores.md).

### `create`  ⚠️ write

Create a Cloud Healthcare API consent store.

```bash
gcloud healthcare consent-stores create CONSENT_STORE
gcloud healthcare consent-stores create test-consent-store --labels=key1=value1,key2=value2 --dataset=test-dataset
```

- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…
- `--labels`: List of label KEY=VALUE pairs to add. Keys must start with a lowercase…
- `--dataset`: Cloud Healthcare dataset. To set the `dataset` attribute: * provide the…
