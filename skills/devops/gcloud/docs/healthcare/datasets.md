# `gcloud healthcare datasets`

Manage Cloud Healthcare API datasets. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add an IAM policy binding to a Cloud Healthcare API dataset.

```bash
gcloud healthcare datasets add-iam-policy-binding DATASET --member --role
gcloud healthcare datasets add-iam-policy-binding test-dataset --member='user:test-user@gmail.com' --role='roles/editor'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…

Flags: `--condition`, `--condition-from-file`

### `create`  ⚠️ write

Create a Cloud Healthcare API dataset.

```bash
gcloud healthcare datasets create DATASET
gcloud healthcare datasets create test-dataset
gcloud healthcare datasets create test-dataset --location=asia-northeast1
```

- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…

Flags: `--async`, `--encryption-key`, `--time-zone`

### `deidentify`  ⚠️ write

Create a new Cloud Healthcare API dataset containing de-identified data from the source dataset.

```bash
gcloud healthcare datasets deidentify DATASET --destination-dataset
gcloud healthcare datasets deidentify test-dataset --destination-dataset=projects/{projectId}/locations/us-central1/datasets/test-deid-dataset --default-fhir-config --dicom-filter-tags=MediaStorageSOPClassUID,SeriesInstanceUID,StudyInstanceUID
```

- `--destination-dataset`: The name of the dataset resource to which the redacted data should be written…
- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…
- `--default-fhir-config`: Deidentify FHIR data with default configurations.
- `--dicom-filter-tags`: Tags to be filtered. Tags must be DICOM Data Elements, File Meta Elements, or…

Flags: `--async`, `--text-redaction-mode`

### `delete`  ⚠️ write

Delete a Cloud Healthcare API dataset.

```bash
gcloud healthcare datasets delete DATASET
gcloud healthcare datasets delete test-dataset
```

- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…

### `describe`

Describe a Cloud Healthcare API dataset.

```bash
gcloud healthcare datasets describe DATASET
gcloud healthcare datasets describe test-dataset
```

- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…

### `get-iam-policy`

Retrieve the IAM policy for a Cloud Healthcare API dataset.

```bash
gcloud healthcare datasets get-iam-policy DATASET
gcloud healthcare datasets get-iam-policy test-dataset
```

- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List Cloud Healthcare API datasets.

```bash
gcloud healthcare datasets list
gcloud healthcare datasets list
gcloud healthcare datasets list --location=europe-west2
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `remove-iam-policy-binding`  ⚠️ write

Remove an IAM policy binding to a Cloud Healthcare API dataset.

```bash
gcloud healthcare datasets remove-iam-policy-binding DATASET --member --role
gcloud healthcare datasets remove-iam-policy-binding test-dataset --member='user:test-user@gmail.com' --role='roles/editor'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…

Flags: `--all`, `--condition`, `--condition-from-file`

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a Cloud Healthcare API dataset.

```bash
gcloud healthcare datasets set-iam-policy DATASET POLICY_FILE
gcloud healthcare datasets set-iam-policy my-dataset policy.json
```

- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…

### `update`  ⚠️ write

Update a Cloud Healthcare API dataset.

```bash
gcloud healthcare datasets update DATASET
gcloud healthcare datasets update test-dataset --time-zone=PDT
```

- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…
- `--time-zone`: Default timezone used by this dataset.
