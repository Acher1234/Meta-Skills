# `gcloud healthcare consent-stores`

Manage Cloud Healthcare API consent stores. Back to [consent-stores](../consent-stores.md).

### `evaluate-user-consents`  ⚠️ write

Check the consents for a particular user's data.

```bash
gcloud healthcare consent-stores evaluate-user-consents CONSENT_STORE --user-id
gcloud healthcare consent-stores evaluate-user-consents test-consent-store --user-id=test-user-id --request-attributes=organization=admins,use_case=research --dataset=test-dataset
```

- `--user-id`: The unique identifier of the user to evaluate consents for.
- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…
- `--request-attributes`: Comma-separated list of request attributes associated with this access…
- `--dataset`: Cloud Healthcare dataset. To set the `dataset` attribute: * provide the…

Flags: `--consent-list`, `--page-size`, `--page-token`, `--resource-attributes`, `--response-view`
