# `gcloud firestore operations`

Manage Long Running Operations for Cloud Firestore. Back to [index](index.md).

### `cancel`  ⚠️ write

Cancel a currently-running Cloud Firestore admin operation.

```bash
gcloud firestore operations cancel NAME
gcloud firestore operations cancel exampleOperationId
```

Flags: `--database`

### `delete`  ⚠️ write

Delete a completed Cloud Firestore admin operation.

```bash
gcloud firestore operations delete NAME
gcloud firestore operations delete exampleOperationId
```

Flags: `--database`

### `describe`

Retrieves information about a Cloud Firestore admin operation.

```bash
gcloud firestore operations describe NAME
gcloud firestore operations describe exampleOperationId
```

Flags: `--database`

### `list`

List pending Cloud Firestore admin operations and their status.

```bash
gcloud firestore operations list
gcloud firestore operations list
gcloud firestore operations list --filter="done:true"
```

- `--filter`: Apply a Boolean filter _EXPRESSION_ to each resource item to be listed. If the…

Flags: `--database`, `--limit`, `--page-size`, `--sort-by`, `--uri`
