# `gcloud datastore`

Manage your Cloud Datastore resources. Back to [index](index.md).

### `export`

Export Cloud Datastore entities to Google Cloud Storage.

```bash
gcloud datastore export OUTPUT_URL_PREFIX
gcloud datastore export gs://exampleBucket --namespaces='exampleNs' --project='exampleProject'
gcloud datastore export gs://exampleBucket --kinds='exampleKind,otherKind' --namespaces='exampleNs' --project='exampleProject'
```

- `--namespaces`: A list specifying what namespaces will be included in the operation. When…
- `--kinds`: A list specifying what kinds will be included in the operation. When omitted,…

Flags: `--async`, `--operation-labels`

### `import`  ⚠️ write

Import Cloud Datastore entities from Google Cloud Storage.

```bash
gcloud datastore import INPUT_URL
gcloud datastore import gs://exampleBucket/exampleExport/exampleExport.overall_export_metadata
gcloud datastore import gs://exampleBucket/exampleExport/exampleExport.overall_export_metadata --async
```

- `--async`: Return immediately, without waiting for the operation in progress to complete.

Flags: `--kinds`, `--namespaces`, `--operation-labels`
