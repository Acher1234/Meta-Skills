# `gcloud storage managed-folders`

Manage Cloud Storage managed folders. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add an IAM policy binding to a managed folder.

```bash
gcloud storage managed-folders add-iam-policy-binding URL --member --role
gcloud storage managed-folders add-iam-policy-binding gs://bucket/managed-folder --member=user:john.doe@example.com --role=roles/storage.objectCreator
gcloud storage managed-folders add-iam-policy-binding gs://bucket/managed-folder --member=allUsers --role=roles/storage.objectViewer
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…

Flags: `--condition`, `--condition-from-file`

### `create`  ⚠️ write

Create managed folders.

```bash
gcloud storage managed-folders create URL …
gcloud storage managed-folders create gs://my-bucket/folder/
```

Flags: `--additional-headers`

### `delete`  ⚠️ write

Delete managed folders.

```bash
gcloud storage managed-folders delete URL …
gcloud storage managed-folders delete gs://my-bucket/folder/
```

Flags: `--additional-headers`, `--continue-on-error`

### `describe`

Describe managed folders.

```bash
gcloud storage managed-folders describe URL
gcloud storage managed-folders describe gs://my-bucket/folder/
```

Flags: `--additional-headers`, `--raw`

### `get-iam-policy`

Get the IAM policy for a managed folder.

```bash
gcloud storage managed-folders get-iam-policy URL
gcloud storage managed-folders get-iam-policy gs://bucket/managed-folder/
gcloud storage managed-folders get-iam-policy gs://bucket/managed-folder/ > policy.txt
```

### `list`

List managed folders.

```bash
gcloud storage managed-folders list URL …
gcloud storage managed-folders list gs://my-bucket/
```

Flags: `--additional-headers`, `--filter`, `--limit`, `--page-size`, `--raw`, `--sort-by`, `--uri`

### `remove-iam-policy-binding`  ⚠️ write

Remove an IAM policy binding from a managed folder.

```bash
gcloud storage managed-folders remove-iam-policy-binding URL --member --role
gcloud storage managed-folders remove-iam-policy-binding gs://bucket/managed-folder --member=user:john.doe@example.com --role=roles/storage.objectCreator
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.

Flags: `--all`, `--condition`, `--condition-from-file`

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a managed folder.

```bash
gcloud storage managed-folders set-iam-policy URLS … POLICY_FILE
gcloud storage managed-folders set-iam-policy gs://bucket/managed-folder POLICY-FILE
```

Flags: `--continue-on-error`, `--etag`
