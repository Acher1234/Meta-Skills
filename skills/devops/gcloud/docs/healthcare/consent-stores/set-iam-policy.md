# `gcloud healthcare consent-stores`

Manage Cloud Healthcare API consent stores. Back to [consent-stores](../consent-stores.md).

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a Cloud Healthcare API consent store.

```bash
gcloud healthcare consent-stores set-iam-policy CONSENT_STORE POLICY_FILE
gcloud healthcare consent-stores set-iam-policy test-consent-store policy.json --dataset=test-dataset
```

- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…
- `--dataset`: Cloud Healthcare dataset. To set the `dataset` attribute: * provide the…
