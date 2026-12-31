# `gcloud source repos`

Manage cloud source repositories. Back to [index](index.md).

### `clone`  ⚠️ write

Clone a cloud source repository.

```bash
gcloud source repos clone REPOSITORY_NAME [DIRECTORY_NAME]
gcloud init
gcloud source repos clone REPOSITORY_NAME DIRECTORY_NAME
```

Flags: `--dry-run`

### `create`  ⚠️ write

Create a cloud source repository.

```bash
gcloud source repos create REPOSITORY_NAME
```

### `delete`  ⚠️ write

Delete a cloud source repository.

```bash
gcloud source repos delete REPOSITORY_NAME
```

Flags: `--force`

### `describe`

Describe a cloud source repository.

```bash
gcloud source repos describe REPOSITORY_NAME
```

### `get-iam-policy`

Get the IAM policy for the named cloud source repository.

```bash
gcloud source repos get-iam-policy REPOSITORY_NAME
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List the repositories the currently active project.

```bash
gcloud source repos list
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `set-iam-policy`  ⚠️ write

Set the IAM policy for the named repository.

```bash
gcloud source repos set-iam-policy REPOSITORY_NAME POLICY_FILE
```

### `update`  ⚠️ write

Update the configuration of a Cloud Source Repository.

```bash
gcloud source repos update REPO
```

Flags: `--message-format`, `--service-account`, `--topic-project` (+3 more: `--help`)
