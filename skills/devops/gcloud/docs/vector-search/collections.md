# `gcloud vector-search collections`

Manage Collection resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a collection.

```bash
gcloud vector-search collections create COLLECTION
gcloud vector-search collections create my-collection --location=us-central1
gcloud vector-search collections create my-collection --location=us-central1 --display-name='My Collection' --data-schema='{"type":"object","properties":{"year":{"type":"number"},"genre":{"type":"string"},"director":{"type":"string"},"title":{"type":"string"}}}' --vector-schema='{"plot_embedding":{"denseVector":{"dimensions":3}},"genre_embedding":{"denseVector":{"dimensions":4}},"sparse_embedding":{"sparseVector":{}}}' --project=my-project
```

- `--location`: The location id of the collection resource. To set the `location` attribute: *…
- `--display-name`: User-specified display name of the collection
- `--data-schema`: JSON Schema for data. Field names must contain only alphanumeric characters,…
- `--vector-schema`: Schema for vector fields. Only vector fields in this schema will be…

Flags: `--async`, `--description`, `--encryption-spec-crypto-key-name`, `--labels`, `--request-id`

### `delete`  ⚠️ write

Delete a collection.

```bash
gcloud vector-search collections delete COLLECTION
gcloud vector-search collections delete my-collection --location=us-central1 --project=my-project
gcloud vector-search collections delete my-collection --location=us-central1 --project=my-project --force
```

- `--location`: The location id of the collection resource. To set the `location` attribute: *…
- `--force`: If set to true, any Indexes and DataObjects from this Collection will also be…

Flags: `--async`, `--request-id`

### `describe`

Describe a collection.

```bash
gcloud vector-search collections describe COLLECTION
gcloud vector-search collections describe my-collection --location=us-central1 --project=my-project
```

- `--location`: The location id of the collection resource. To set the `location` attribute: *…

### `export-data-objects`  ⚠️ write

Export data objects from a collection.

```bash
gcloud vector-search collections export-data-objects COLLECTION --gcs-destination-export-uri --gcs-destination-format
gcloud vector-search collections export-data-objects my-collection --location=us-central1 --gcs-destination-export-uri=gs://my-bucket/export/ --gcs-destination-format=jsonl --project=my-project
```

- `--gcs-destination-export-uri`: URI prefix of the Cloud Storage where to export Data Objects. The bucket is…
- `--gcs-destination-format`: The format of the exported Data Objects. _GCS_DESTINATION_FORMAT_ must be…
- `--location`: The location id of the collection resource. To set the `location` attribute: *…

Flags: `--async`, `--excluded-fields`, `--included-fields`

### `import-data-objects`  ⚠️ write

Import data objects into a collection.

```bash
gcloud vector-search collections import-data-objects COLLECTION --gcs-import-contents-uri --gcs-import-error-uri
gcloud vector-search collections import-data-objects my-collection --location=us-central1 --gcs-import-contents-uri=gs://my-bucket/contents/ --gcs-import-error-uri=gs://my-bucket/errors/ --project=my-project
```

- `--gcs-import-contents-uri`: URI prefix of the Cloud Storage DataObjects to import.
- `--gcs-import-error-uri`: URI prefix of the Cloud Storage location to write any errors encountered…
- `--location`: The location id of the collection resource. To set the `location` attribute: *…

Flags: `--async`, `--gcs-import-output-uri`

### `list`

List collections.

```bash
gcloud vector-search collections list --location
gcloud vector-search collections list --location=us-central1 --project=my-project
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a collection.

```bash
gcloud vector-search collections update COLLECTION
gcloud vector-search collections update my-collection --location=us-central1 --display-name='My Updated Collection' --project=my-project
```

- `--location`: The location id of the collection resource. To set the `location` attribute: *…
- `--display-name`: User-specified display name of the collection

Flags: `--async`, `--data-schema`, `--description`, `--labels`, `--request-id`, `--vector-schema` (+6 more: `--help`)
