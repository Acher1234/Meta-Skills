# `gcloud healthcare dicom-stores import`

Manage Cloud Healthcare API DICOM store imports. Back to [index](index.md).

### `gcs`  ⚠️ write

Import DICOM objects into a Cloud Healthcare API DICOM store.

```bash
gcloud healthcare dicom-stores import gcs DICOM_STORE --gcs-uri
gcloud healthcare dicom-stores import gcs test-dicom-store --gcs-uri="gs://testGcsBucket/someFolder/*" --dataset=test-dataset
```

- `--gcs-uri`: Google Cloud Storage URI containing DICOM object data. It must match…
- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…
- `--dataset`: Cloud Healthcare dataset. To set the `dataset` attribute: * provide the…

Flags: `--async`
