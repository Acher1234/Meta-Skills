# `gcloud healthcare dicom-stores export`

Manage Cloud Healthcare API DICOM store exports. Back to [index](index.md).

### `bq`  ⚠️ write

Export a Cloud Healthcare API API DICOM store to BigQuery.

```bash
gcloud healthcare dicom-stores export bq DICOM_STORE --bq-table
gcloud healthcare dicom-stores export bq test-dicom-store --bq-table=bq://my-project.testdataset.testtable --dataset=test-dataset --write-disposition=write-truncate
gcloud healthcare dicom-stores export bq test-dicom-store --bq-table=bq://my-project.testdataset.testtable --dataset=test-dataset --write-disposition=write-append
```

- `--bq-table`: The BigQuery table where the DICOM store should be written. If this table does…
- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…
- `--dataset`: Cloud Healthcare dataset. To set the `dataset` attribute: * provide the…
- `--write-disposition`: Determines whether the existing table in the destination is to be overwritten…

Flags: `--async`, `--overwrite-table`

### `gcs`  ⚠️ write

Export a Cloud Healthcare API DICOM store to Google Cloud Storage.

```bash
gcloud healthcare dicom-stores export gcs DICOM_STORE --gcs-uri-prefix
gcloud healthcare dicom-stores export gcs test-dicom-store --gcs-uri-prefix=gs://testGcsBucket/someFolder --mime-type=application/dicom --dataset=test-dataset
```

- `--gcs-uri-prefix`: URI for a Google Cloud Storage directory to which result files should be…
- `--location`: Google Cloud location. To set the `location` attribute: * provide the argument…
- `--mime-type`: 'MIME types supported by DICOM spec. Each file will be written in the…
- `--dataset`: Cloud Healthcare dataset. To set the `dataset` attribute: * provide the…

Flags: `--async`
