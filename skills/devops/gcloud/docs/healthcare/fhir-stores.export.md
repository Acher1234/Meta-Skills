# `gcloud healthcare fhir-stores export`

Manage Cloud Healthcare API FHIR store exports. Back to [index](index.md).

### `bq`  ⚠️ write

Export Cloud Healthcare API FHIR resources to BigQuery.

```bash
gcloud healthcare fhir-stores export bq FHIR_STORE --bq-dataset --schema-type
gcloud healthcare fhir-stores export bq test-fhir-store --bq-dataset=bq://my-project.bqdataset --dataset=test-dataset
gcloud healthcare fhir-stores export bq test-fhir-store --bq-dataset=bq://my-project.bqdataset --dataset=test-dataset --schema-type=analytics --recursive-depth=3
```

- `--bq-dataset`: BigQuery dataset that houses the BigQuery tables.
- `--schema-type`: Specifies the output schema type. _SCHEMA_TYPE_ must be one of: *analytics*:::…
- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…
- `--dataset`: Cloud Healthcare dataset. To set the `dataset` attribute: * provide the…
- `--recursive-depth`: The depth for all recursive structures in the output analytics schema. For…

Flags: `--async`, `--resource-type`, `--since`, `--write-disposition`

### `gcs`  ⚠️ write

Export Cloud Healthcare API FHIR resources to Google Cloud Storage.

```bash
gcloud healthcare fhir-stores export gcs FHIR_STORE --gcs-uri
gcloud healthcare fhir-stores export gcs test-fhir-store --gcs-uri=gs://testGcsBucket/someFolder --dataset=test-dataset
```

- `--gcs-uri`: The Cloud Storage destination location. Specify a path to a Cloud Storage…
- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…
- `--dataset`: Cloud Healthcare dataset. To set the `dataset` attribute: * provide the…

Flags: `--async`, `--resource-type`, `--since`
