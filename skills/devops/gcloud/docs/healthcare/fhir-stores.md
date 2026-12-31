# `gcloud healthcare fhir-stores`

Manage Cloud Healthcare API FHIR stores. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add an IAM policy binding to a Cloud Healthcare API FHIR store.

```bash
gcloud healthcare fhir-stores add-iam-policy-binding FHIR_STORE --member --role
gcloud healthcare fhir-stores add-iam-policy-binding test-fhir-store --dataset=test-dataset --member='user:test-user@gmail.com' --role='roles/editor'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…
- `--dataset`: Cloud Healthcare dataset. To set the `dataset` attribute: * provide the…

Flags: `--condition`, `--condition-from-file`

### `create`  ⚠️ write

Create a Cloud Healthcare API FHIR store.

```bash
gcloud healthcare fhir-stores create FHIR_STORE --version
gcloud healthcare fhir-stores create test-fhir-store --dataset=test-dataset --version=r4
gcloud healthcare fhir-stores create test-fhir-store --dataset=test-dataset --version=r4 --pubsub-topic=projects/my-project/topics/test-pubsub-topic
```

- `--version`: The FHIR specification version that this FHIR store supports natively. This…
- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…
- `--dataset`: Cloud Healthcare dataset. To set the `dataset` attribute: * provide the…
- `--pubsub-topic`: Google Cloud Pub/Sub topic to send updates to. Note, a topic needs to be…

Flags: `--disable-referential-integrity`, `--disable-resource-versioning`, `--enable-update-create`

### `deidentify`  ⚠️ write

De-identify data from the source store and write it to the destination store.

```bash
gcloud healthcare fhir-stores deidentify FHIR_STORE --destination-store
gcloud healthcare fhir-stores deidentify test-fhir-store --destination-store=projects/{projectId}/locations/us-central1/datasets/{datasetId}/fhirStores/test-deid-fhir-store
```

- `--destination-store`: The name of the FHIR store to which the redacted data should be written (e.g.,…
- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…

Flags: `--async`, `--dataset`

### `delete`  ⚠️ write

Delete a Cloud Healthcare API FHIR store.

```bash
gcloud healthcare fhir-stores delete FHIR_STORE
gcloud healthcare fhir-stores delete test-fhir-store --dataset=test-dataset
```

- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…
- `--dataset`: Cloud Healthcare dataset. To set the `dataset` attribute: * provide the…

### `describe`

Describe a Cloud Healthcare API FHIR store.

```bash
gcloud healthcare fhir-stores describe FHIR_STORE
gcloud healthcare fhir-stores describe test-fhir-store --dataset=test-dataset
```

- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…
- `--dataset`: Cloud Healthcare dataset. To set the `dataset` attribute: * provide the…

### `get-iam-policy`

Retrieve the IAM policy for a Cloud Healthcare API FHIR store.

```bash
gcloud healthcare fhir-stores get-iam-policy FHIR_STORE
gcloud healthcare fhir-stores get-iam-policy test-fhir-store --dataset=test-dataset
```

- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…
- `--dataset`: Cloud Healthcare dataset. To set the `dataset` attribute: * provide the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List Cloud Healthcare API FHIR stores.

```bash
gcloud healthcare fhir-stores list --dataset
gcloud healthcare fhir-stores list --dataset=test-dataset
```

- `--dataset`: ID of the dataset or fully qualified identifier for the dataset. To set the…
- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `metrics`  ⚠️ write

Gets the metrics for a Cloud Healthcare API FHIR store.

```bash
gcloud healthcare fhir-stores metrics FHIR_STORE
gcloud healthcare fhir-stores metrics test-fhir-store --dataset=test-dataset
```

- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…
- `--dataset`: Cloud Healthcare dataset. To set the `dataset` attribute: * provide the…

### `remove-iam-policy-binding`  ⚠️ write

Remove an IAM policy binding from a Cloud Healthcare API FHIR store.

```bash
gcloud healthcare fhir-stores remove-iam-policy-binding FHIR_STORE --member --role
gcloud healthcare fhir-stores remove-iam-policy-binding test-fhir-store --dataset=test-dataset --member='user:test-user@gmail.com' --role='roles/editor'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…
- `--dataset`: Cloud Healthcare dataset. To set the `dataset` attribute: * provide the…

Flags: `--all`, `--condition`, `--condition-from-file`

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a Cloud Healthcare API FHIR store.

```bash
gcloud healthcare fhir-stores set-iam-policy FHIR_STORE POLICY_FILE
gcloud healthcare fhir-stores set-iam-policy test-fhir-store policy.json --dataset=test-dataset
```

- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…
- `--dataset`: Cloud Healthcare dataset. To set the `dataset` attribute: * provide the…

### `update`  ⚠️ write

Update a Cloud Healthcare API FHIR store.

```bash
gcloud healthcare fhir-stores update FHIR_STORE
gcloud healthcare fhir-stores update test-fhir-store --pubsub-topic=projects/my-project/topics/test-pubsub-topic
```

- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…
- `--pubsub-topic`: Google Cloud Pub/Sub topic to send updates to. Note, a topic needs to be…

Flags: `--dataset`, `--enable-update-create`
