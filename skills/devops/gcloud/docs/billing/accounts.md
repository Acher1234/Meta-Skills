# `gcloud billing accounts`

Manage billing accounts. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add an IAM policy binding to a Cloud Billing account.

```bash
gcloud billing accounts add-iam-policy-binding ACCOUNT_ID --member --role
gcloud billing accounts add-iam-policy-binding 123456-789876-543210 --member='user:someone@example.com' --role='roles/billing.admin'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…

### `describe`

Show metadata for a billing account.

```bash
gcloud billing accounts describe ACCOUNT_ID
gcloud billing accounts describe 0X0X0X-0X0X0X-0X0X0X
```

### `get-iam-policy`

Get the IAM policy for a Cloud Billing account.

```bash
gcloud billing accounts get-iam-policy ACCOUNT_ID
gcloud billing accounts get-iam-policy my-account
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List all active billing accounts.

```bash
gcloud billing accounts list
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `remove-iam-policy-binding`  ⚠️ write

Remove an IAM policy binding from a Cloud Billing account.

```bash
gcloud billing accounts remove-iam-policy-binding ACCOUNT_ID --member --role
gcloud billing accounts remove-iam-policy-binding 123456-789876-543210 --member='user:someone@example.com' --role='roles/billing.admin'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a Cloud Billing account.

```bash
gcloud billing accounts set-iam-policy ACCOUNT_ID POLICY_FILE
gcloud billing accounts set-iam-policy 123456-789876-543210 policy.json
```
