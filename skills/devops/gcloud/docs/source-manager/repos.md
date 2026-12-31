# `gcloud source-manager repos`

Manage Secure Source Manager repositories. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add an IAM policy binding to a Secure Source Manager repository.

```bash
gcloud source-manager repos add-iam-policy-binding REPOSITORY --member --role
gcloud source-manager repos add-iam-policy-binding my-repo --region=us-central1 --member=user:test-user@gmail.com --role=roles/securesourcemanager.repoAdmin
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--region`: Secure Source Manager location. To set the `region` attribute: * provide the…

Flags: `--endpoint-mode`

### `create`  ⚠️ write

Create a Secure Source Manager repository.

```bash
gcloud source-manager repos create REPOSITORY --instance
gcloud source-manager repos create my-repo --region=us-central1 --instance=my-instance
```

- `--instance`: A Secure Source Manager instance ID.
- `--region`: Secure Source Manager location. To set the `region` attribute: * provide the…

Flags: `--default-branch`, `--description`, `--enable-vulnerability-scanning`, `--endpoint-mode`, `--gitignores`, `--license`, `--readme`, `--service-account`

### `delete`  ⚠️ write

Delete a Secure Source Manager repository.

```bash
gcloud source-manager repos delete REPOSITORY
gcloud source-manager repos delete my-repo --region=us-central1
```

- `--region`: Secure Source Manager location. To set the `region` attribute: * provide the…

Flags: `--allow-missing`, `--endpoint-mode`

### `describe`

Describe a Secure Source Manager repository.

```bash
gcloud source-manager repos describe REPOSITORY
gcloud source-manager repos describe my-repo --region=us-central1
```

- `--region`: Secure Source Manager location. To set the `region` attribute: * provide the…

Flags: `--endpoint-mode`

### `get-iam-policy`

Get the IAM policy for a Secure Source Manager repository.

```bash
gcloud source-manager repos get-iam-policy REPOSITORY
gcloud source-manager repos get-iam-policy my-repo --region=us-central1
```

- `--region`: Secure Source Manager location. To set the `region` attribute: * provide the…

Flags: `--endpoint-mode`, `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List all repositories under a Secure Source Manager instance.

```bash
gcloud source-manager repos list --instance --region
gcloud source-manager repos list --region=us-central1 --instance=my-instance
```

- `--region`: ID of the location or fully qualified identifier for the location. To set the…
- `--instance`: A Secure Source Manager instance ID.

Flags: `--endpoint-mode`, `--limit`, `--page-size`

### `remove-iam-policy-binding`  ⚠️ write

Remove an IAM policy binding from a Secure Source Manager repository.

```bash
gcloud source-manager repos remove-iam-policy-binding REPOSITORY --member --role
gcloud source-manager repos remove-iam-policy-binding my-repo --region=us-central1 --member=user:test-user@gmail.com --role=roles/securesourcemanager.repoAdmin
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--region`: Secure Source Manager location. To set the `region` attribute: * provide the…

Flags: `--endpoint-mode`

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a Secure Source Manager repository.

```bash
gcloud source-manager repos set-iam-policy REPOSITORY POLICY_FILE
gcloud source-manager repos set-iam-policy my-repo --region=us-central1 policy.json
```

- `--region`: Secure Source Manager location. To set the `region` attribute: * provide the…

Flags: `--endpoint-mode`

### `update`  ⚠️ write

Update a Secure Source Manager repository.

```bash
gcloud source-manager repos update REPOSITORY
gcloud source-manager repos update my-repo --description="new description" --region=us-central1
```

- `--region`: Secure Source Manager location. To set the `region` attribute: * provide the…
- `--description`: Description of the repository. Cannot exceed 500 characters.

Flags: `--enable-vulnerability-scanning`, `--endpoint-mode`, `--service-account`, `--validate-only`
