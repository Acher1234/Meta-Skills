# `gcloud healthcare fhir-stores import`

Manage Cloud Healthcare API FHIR store imports. Back to [index](index.md).

### `gcs`  ⚠️ write

Import FHIR resources from Google Cloud Storage into a Cloud Healthcare API FHIR store.

```bash
gcloud healthcare fhir-stores import gcs FHIR_STORE --gcs-uri
gcloud healthcare fhir-stores import gcs test-fhir-store --gcs-uri=gs://testGcsBucket/someFolder/* --dataset=test-dataset
gcloud healthcare fhir-stores import gcs test-fhir-store --gcs-uri=gs://testGcsBucket/someFolder/* --dataset=test-dataset --content-structure=RESOURCE
```

- `--gcs-uri`: Cloud Storage source data locations. Each Cloud Storage object should be a…
- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…
- `--dataset`: Cloud Healthcare dataset. To set the `dataset` attribute: * provide the…
- `--content-structure`: Content structure in the source location. The default is BUNDLE.…

Flags: `--async`
