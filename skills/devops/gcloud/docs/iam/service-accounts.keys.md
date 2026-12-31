# `gcloud iam service-accounts keys`

Manage service account keys. Back to [index](index.md).

### `create`  ⚠️ write

Create a service account key.

```bash
gcloud iam service-accounts keys create OUTPUT-FILE --iam-account
gcloud iam service-accounts keys create key.json --iam-account=my-iam-account@my-project.iam.gserviceaccount.com
```

- `--iam-account`: The service account for which to create a key. To list all service accounts in…

Flags: `--key-file-type`

### `delete`  ⚠️ write

Delete a service account key.

```bash
gcloud iam service-accounts keys delete KEY-ID --iam-account
gcloud iam service-accounts keys delete b4f1037aeef9ab37deee9 --iam-account=my-iam-account@my-project.iam.gserviceaccount.com
```

- `--iam-account`: The service account from which to delete a key. To list all service accounts…

### `disable`  ⚠️ write

Disable a service account key.

```bash
gcloud iam service-accounts keys disable IAM_KEY
```

Flags: `--iam-account`

### `enable`  ⚠️ write

Enable a service account key.

```bash
gcloud iam service-accounts keys enable IAM_KEY
```

Flags: `--iam-account`

### `list`

List the keys for a service account.

```bash
gcloud iam service-accounts keys list --iam-account
gcloud iam service-accounts keys list --iam-account=my-iam-account@my-project.iam.gserviceaccount.com --managed-by=user --created-before=2015-07-19T12:00:00Z
```

- `--iam-account`: A textual name to display for the account.
- `--managed-by`: The types of keys to list. _MANAGED_BY_ must be one of: *user*, *system*, *any*.
- `--created-before`: Return only keys created before the specified time. Common time formats are…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `upload`  ⚠️ write

Upload a public key for an IAM service account.

```bash
gcloud iam service-accounts keys upload PUBLIC_KEY_FILE --iam-account
```

- `--iam-account`: ID of the iamAccount or fully qualified identifier for the iamAccount. To set…
