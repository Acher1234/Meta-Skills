# `gcloud iam service-accounts`

Create and manipulate service accounts. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add an IAM policy binding to an IAM service account.

```bash
gcloud iam service-accounts add-iam-policy-binding SERVICE_ACCOUNT --member --role
gcloud iam service-accounts add-iam-policy-binding my-iam-account@my-project.iam.gserviceaccount.com --member='user:test-user@gmail.com' --role='roles/editor'
gcloud iam service-accounts add-iam-policy-binding test-proj1@example.domain.com --member='serviceAccount:test-proj1@example.domain.com' --role='roles/editor'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…

Flags: `--condition`, `--condition-from-file`

### `create`  ⚠️ write

Create a service account for a project.

```bash
gcloud iam service-accounts create NAME
gcloud iam service-accounts create some-account-name --display-name="My Service Account"
```

- `--display-name`: A textual name to display for the account.

Flags: `--description`

### `delete`  ⚠️ write

Delete a service account from a project.

```bash
gcloud iam service-accounts delete SERVICE_ACCOUNT
gcloud iam service-accounts delete my-iam-account@my-project.iam.gserviceaccount.com
```

### `describe`

Show metadata for a service account from a project.

```bash
gcloud iam service-accounts describe SERVICE_ACCOUNT
gcloud iam service-accounts describe my-iam-account@my-project.iam.gserviceaccount.com
```

### `disable`  ⚠️ write

Disable an IAM service account.

```bash
gcloud iam service-accounts disable SERVICE_ACCOUNT
gcloud iam service-accounts disable my-iam-account@my-project.iam.gserviceaccount.com
```

### `enable`  ⚠️ write

Enable an IAM service account.

```bash
gcloud iam service-accounts enable SERVICE_ACCOUNT
gcloud iam service-accounts enable my-iam-account@my-project.iam.gserviceaccount.com
```

### `get-iam-policy`

Get the IAM policy for a service account.

```bash
gcloud iam service-accounts get-iam-policy SERVICE_ACCOUNT
gcloud iam service-accounts get-iam-policy my-iam-account@my-project.iam.gserviceaccount.com
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List all of a project's service accounts.

```bash
gcloud iam service-accounts list
gcloud iam service-accounts list
```

Flags: `--filter`, `--limit`, `--sort-by`, `--uri`

### `remove-iam-policy-binding`  ⚠️ write

Remove IAM policy binding from a service account.

```bash
gcloud iam service-accounts remove-iam-policy-binding SERVICE_ACCOUNT --member --role
gcloud iam service-accounts remove-iam-policy-binding my-iam-account@my-project.iam.gserviceaccount.com --member='user:test-user@gmail.com' --role='roles/editor'
gcloud iam service-accounts remove-iam-policy-binding my-iam-account@my-project.iam.gserviceaccount.com --member='allAuthenticatedUsers' --role='roles/editor'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.

Flags: `--all`, `--condition`, `--condition-from-file`

### `set-iam-policy`  ⚠️ write

Set IAM policy for a service account.

```bash
gcloud iam service-accounts set-iam-policy SERVICE_ACCOUNT POLICY_FILE
gcloud iam service-accounts set-iam-policy my-iam-account@my-project.iam.gserviceaccount.com policy.json
```

### `sign-blob`  ⚠️ write

Sign a blob with a managed service account key.

```bash
gcloud iam service-accounts sign-blob INPUT-FILE OUTPUT-FILE --iam-account
gcloud iam service-accounts sign-blob --iam-account=my-iam-account@my-project.iam.gserviceaccount.com input.bin output.bin
```

- `--iam-account`: The service account to sign as.

### `sign-jwt`  ⚠️ write

Sign a JWT with a managed service account key.

```bash
gcloud iam service-accounts sign-jwt INPUT-FILE OUTPUT-FILE --iam-account
gcloud iam service-accounts sign-jwt --iam-account=my-iam-account@my-project.iam.gserviceaccount.com input.json output.jwt
```

- `--iam-account`: The service account to sign as.

### `undelete`  ⚠️ write

Undelete a service account for a project.

```bash
gcloud iam service-accounts undelete ACCOUNT_ID
gcloud iam service-accounts undelete 103271949540120710052
```

### `update`  ⚠️ write

Update an IAM service account.

```bash
gcloud iam service-accounts update SERVICE_ACCOUNT
gcloud iam service-accounts update my-iam-account@my-project.iam.gserviceaccount.com --description="Updated description." --display-name="Updated Name"
```

- `--description`: The new textual description for the account.
- `--display-name`: The new textual name to display for the account.
