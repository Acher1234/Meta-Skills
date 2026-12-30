# `gcloud healthcare dicom-stores`

Manage Cloud Healthcare API DICOM stores. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add an IAM policy binding to a Cloud Healthcare API DICOM store.

```bash
gcloud healthcare dicom-stores add-iam-policy-binding DICOM_STORE --member --role
gcloud healthcare dicom-stores add-iam-policy-binding test-dicom-store --dataset=test-dataset --member='user:test-user@gmail.com' --role='roles/editor'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…
- `--dataset`: Cloud Healthcare dataset. To set the `dataset` attribute: * provide the…

Flags: `--condition`, `--condition-from-file`

### `create`  ⚠️ write

Create a Cloud Healthcare API DICOM store.

```bash
gcloud healthcare dicom-stores create DICOM_STORE
gcloud healthcare dicom-stores create test-dicom-store --dataset=test-dataset
gcloud healthcare dicom-stores create test-dicom-store --dataset=test-dataset --pubsub-topic=projects/my-project/topics/test-pubsub-topic
```

- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…
- `--dataset`: Cloud Healthcare dataset. To set the `dataset` attribute: * provide the…
- `--pubsub-topic`: Google Cloud Pub/Sub topic to send updates to. Note: A topic must be created…

Flags: `--send-for-bulk-import`, `--stream-configs`

### `deidentify`  ⚠️ write

De-identify data from the source store and write it to the destination store.

```bash
gcloud healthcare dicom-stores deidentify DICOM_STORE --destination-store
gcloud healthcare dicom-stores deidentify test-dicom-store --destination-store=projects/{projectId}/locations/us-central1/datasets/{datasetId}/dicomStores/test-deid-dicom-store --dicom-filter-tags=MediaStorageSOPClassUID,SeriesInstanceUID,StudyInstanceUID
```

- `--destination-store`: The name of the DICOM store to which the redacted data should be written…
- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…
- `--dicom-filter-tags`: Tags to be filtered. Tags must be DICOM Data Elements, File Meta Elements, or…

Flags: `--async`, `--dataset`, `--text-redaction-mode`

### `delete`  ⚠️ write

Delete a Cloud Healthcare API DICOM store.

```bash
gcloud healthcare dicom-stores delete DICOM_STORE
gcloud healthcare dicom-stores delete test-dicom-store --dataset=test-dataset
```

- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…
- `--dataset`: Cloud Healthcare dataset. To set the `dataset` attribute: * provide the…

### `describe`

Describe a Cloud Healthcare API DICOM store.

```bash
gcloud healthcare dicom-stores describe DICOM_STORE
gcloud healthcare dicom-stores describe test-dicom-store --dataset=test-dataset
```

- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…
- `--dataset`: Cloud Healthcare dataset. To set the `dataset` attribute: * provide the…

### `get-iam-policy`

Retrieve the IAM policy for a Cloud Healthcare API DICOM store.

```bash
gcloud healthcare dicom-stores get-iam-policy DICOM_STORE
gcloud healthcare dicom-stores get-iam-policy test-dicom-store --dataset=test-dataset
```

- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…
- `--dataset`: Cloud Healthcare dataset. To set the `dataset` attribute: * provide the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List Cloud Healthcare API DICOM stores.

```bash
gcloud healthcare dicom-stores list --dataset
gcloud healthcare dicom-stores list --dataset=test-dataset
```

- `--dataset`: ID of the dataset or fully qualified identifier for the dataset. To set the…
- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `metrics`  ⚠️ write

Get the metrics for a Cloud Healthcare API DICOM store.

```bash
gcloud healthcare dicom-stores metrics DICOM_STORE
gcloud healthcare dicom-stores metrics test-dicom-store --dataset=test-dataset
```

- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…
- `--dataset`: Cloud Healthcare dataset. To set the `dataset` attribute: * provide the…

### `remove-iam-policy-binding`  ⚠️ write

Remove an IAM policy binding from a Cloud Healthcare API DICOM store.

```bash
gcloud healthcare dicom-stores remove-iam-policy-binding DICOM_STORE --member --role
gcloud healthcare dicom-stores remove-iam-policy-binding test-dicom-store --dataset=test-dataset --member='user:test-user@gmail.com' --role='roles/editor'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…
- `--dataset`: Cloud Healthcare dataset. To set the `dataset` attribute: * provide the…

Flags: `--all`, `--condition`, `--condition-from-file`

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a Cloud Healthcare API DICOM store.

```bash
gcloud healthcare dicom-stores set-iam-policy DICOM_STORE POLICY_FILE
gcloud healthcare dicom-stores set-iam-policy test-dicom-store policy.json --dataset=test-dataset
```

- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…
- `--dataset`: Cloud Healthcare dataset. To set the `dataset` attribute: * provide the…

### `update`  ⚠️ write

Update a Cloud Healthcare API DICOM store.

```bash
gcloud healthcare dicom-stores update DICOM_STORE
gcloud healthcare dicom-stores update test-dicom-store --pubsub-topic=projects/my-project/topics/test-pubsub-topic --dataset=test-dataset
```

- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…
- `--pubsub-topic`: Google Cloud Pub/Sub topic to send updates to. Note: A topic must be created…
- `--dataset`: Cloud Healthcare dataset. To set the `dataset` attribute: * provide the…

Flags: `--send-for-bulk-import`, `--stream-configs`
