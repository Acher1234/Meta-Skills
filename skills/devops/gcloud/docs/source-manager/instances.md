# `gcloud source-manager instances`

Manage Secure Source Manager instances. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add an IAM policy binding to a Secure Source Manager instance.

```bash
gcloud source-manager instances add-iam-policy-binding INSTANCE --member --role
gcloud source-manager instances add-iam-policy-binding my-instance --region='us-central1' --member='user:test-user@gmail.com' --role='roles/editor'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--region`: Secure Source Manager location. To set the `region` attribute: * provide the…

Flags: `--endpoint-mode`

### `create`  ⚠️ write

Create a Secure Source Manager instance.

```bash
gcloud source-manager instances create INSTANCE
gcloud source-manager instances create my-instance --region=us-central1
gcloud source-manager instances create my-instance --region=us-central1 --no-async --max-wait=30m
```

- `--region`: Secure Source Manager location. To set the `region` attribute: * provide the…
- `--max-wait`: Time to synchronously wait for the operation to complete, after which the…

Flags: `--async`, `--ca-pool`, `--custom-hostname-api`, `--custom-hostname-git-http`, `--custom-hostname-git-ssh`, `--custom-hostname-html`, `--enable-workforce-identity-federation`, `--endpoint-mode`, `--is-private`, `--kms-key`, `--psc-allowed-projects`

### `delete`  ⚠️ write

Delete a Secure Source Manager instance.

```bash
gcloud source-manager instances delete INSTANCE
gcloud source-manager instances delete my-instance --region=us-central1
gcloud source-manager instances delete my-instance --region=us-central1 --no-async --max-wait=30m
```

- `--region`: Secure Source Manager location. To set the `region` attribute: * provide the…
- `--max-wait`: Time to synchronously wait for the operation to complete, after which the…

Flags: `--async`, `--endpoint-mode`

### `describe`

Describe a Secure Source Manager instance.

```bash
gcloud source-manager instances describe INSTANCE
gcloud source-manager instances describe my-instance --region=us-central1
```

- `--region`: Secure Source Manager location. To set the `region` attribute: * provide the…

Flags: `--endpoint-mode`

### `get-iam-policy`

Get the IAM policy for a Secure Source Manager instance.

```bash
gcloud source-manager instances get-iam-policy INSTANCE
gcloud source-manager instances get-iam-policy my-instance --region=us-central1
```

- `--region`: Secure Source Manager location. To set the `region` attribute: * provide the…

Flags: `--endpoint-mode`, `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List Secure Source Manager instances.

```bash
gcloud source-manager instances list --region
gcloud source-manager instances list --region=us-central1
```

- `--region`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--endpoint-mode`, `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `remove-iam-policy-binding`  ⚠️ write

Remove an IAM policy binding to a Secure Source Manager instance.

```bash
gcloud source-manager instances remove-iam-policy-binding INSTANCE --member --role
gcloud source-manager instances remove-iam-policy-binding my-instance --region='us-central1' --member='user:test-user@gmail.com' --role='roles/editor'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--region`: Secure Source Manager location. To set the `region` attribute: * provide the…

Flags: `--endpoint-mode`

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a Secure Source Manager instance.

```bash
gcloud source-manager instances set-iam-policy INSTANCE POLICY_FILE
gcloud source-manager instances set-iam-policy my-instance --region=us-central1 policy.json
```

- `--region`: Secure Source Manager location. To set the `region` attribute: * provide the…

Flags: `--endpoint-mode`
