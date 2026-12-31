# `gcloud firestore`

Manage your Cloud Firestore resources. Back to [index](index.md).

### `bulk-delete`  ⚠️ write

bulk delete Cloud Firestore documents.

```bash
gcloud firestore bulk-delete
gcloud firestore bulk-delete --collection-ids='specific collection group1','specific collection group2' --async
gcloud firestore bulk-delete --namespace-ids='specific namespace id'
```

- `--collection-ids`: List specifying which collection groups will be included in the operation.…
- `--async`: Return immediately, without waiting for the operation in progress to complete.
- `--namespace-ids`: List specifying which namespaces will be included in the operation. When…

Flags: `--database`

### `export`

export Cloud Firestore documents to Google Cloud Storage.

```bash
gcloud firestore export OUTPUT_URI_PREFIX
gcloud firestore export gs://mybucket/my/path
gcloud firestore export gs://mybucket/my/path --collection-ids='specific collection group1','specific collection group2' --async
```

- `--collection-ids`: List specifying which collection groups will be included in the operation.…
- `--async`: Return immediately, without waiting for the operation in progress to complete.

Flags: `--database`, `--namespace-ids`, `--snapshot-time`

### `import`  ⚠️ write

import Cloud Firestore documents from Google Cloud Storage.

```bash
gcloud firestore import INPUT_URI_PREFIX
gcloud firestore import gs://mybucket/my/path
gcloud firestore import gs://mybucket/my/path --collection-ids='specific collection group1','specific collection group2' --async
```

- `--collection-ids`: List specifying which collection groups will be included in the operation.…
- `--async`: Return immediately, without waiting for the operation in progress to complete.

Flags: `--database`, `--namespace-ids`
