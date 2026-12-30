# `gcloud healthcare consent-stores`

Manage Cloud Healthcare API consent stores. Back to [consent-stores](../consent-stores.md).

### `add-iam-policy-binding`  ⚠️ write

Add an IAM policy binding to a Cloud Healthcare API consent store.

```bash
gcloud healthcare consent-stores add-iam-policy-binding CONSENT_STORE --member --role
gcloud healthcare consent-stores add-iam-policy-binding test-consent-store --dataset=test-dataset --member='user:test-user@gmail.com' --role='roles/editor'
gcloud healthcare consent-stores add-iam-policy-binding test-consent-store --dataset=test-dataset --member='user:test-user@gmail.com' --role='roles/healthcare.consentEditor' --condition='expression=request.time < timestamp("2021-01-01T00:00:00Z"),title=expires_end_of_2020,description=Expires at midnight on 2020-12-31'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…
- `--dataset`: Cloud Healthcare dataset. To set the `dataset` attribute: * provide the…
- `--condition`: A condition to include in the binding. When the condition is explicitly…

Flags: `--condition-from-file`
