# `gcloud datastore operations`

Manage Long Running Operations for Cloud Datastore. Back to [index](index.md).

### `cancel`  ⚠️ write

Cancel a currently-running Cloud Datastore admin operation.

```bash
gcloud datastore operations cancel NAME
gcloud datastore operations cancel exampleId
gcloud datastore operations cancel projects/your-project-id/operations/exampleId
```

### `delete`  ⚠️ write

Delete a completed Cloud Datastore admin operation.

```bash
gcloud datastore operations delete NAME
gcloud datastore operations delete exampleId
gcloud datastore operations delete projects/your-project-id/operations/exampleId
```

### `describe`

Retrieves information about a Cloud Datastore admin operation.

```bash
gcloud datastore operations describe NAME
gcloud datastore operations describe exampleId
gcloud datastore operations describe projects/your-project-id/operations/exampleId
```

### `list`

List pending Cloud Datastore admin operations and their status.

```bash
gcloud datastore operations list
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
