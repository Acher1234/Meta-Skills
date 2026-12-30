# `gcloud dataplex datascans create`

Manage Dataplex Datascans creation. Back to [index](index.md).

### `data-discovery`  ⚠️ write

Create a Dataplex data discovery scan job.

```bash
gcloud dataplex datascans create data-discovery DATASCAN --data-source-resource
gcloud dataplex datascans create data-discovery data-discovery-datascan --project=test-project --location=us-central1 --data-source-resource="//storage.googleapis.com/projects/test-project/buckets/test-bucket"
```

- `--data-source-resource`: Fully-qualified service resource name of the cloud resource bucket that…
- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…

Flags: `--async`, `--bigquery-publishing-connection`, `--bigquery-publishing-dataset-location`, `--bigquery-publishing-dataset-project`, `--bigquery-publishing-table-type`, `--csv-delimiter`, `--csv-disable-type-inference`, `--csv-encoding`, `--csv-header-row-count`, `--csv-quote-character`, `--description`, `--display-name`, `--json-disable-type-inference`, `--json-encoding`, `--labels`, `--on-demand`, `--one-time`, `--schedule`, `--storage-exclude-patterns`, `--storage-include-patterns` (+2 more: `--help`)

### `data-documentation`  ⚠️ write

Create a Dataplex data documentation scan job.

```bash
gcloud dataplex datascans create data-documentation DATASCAN (--data-source-entity \| --data-source-resource)
gcloud dataplex datascans create data-documentation data-documentation-datascan --project=test-project --location=us-central1 --data-source-resource="//bigquery.{universe_domain}/projects/test-project/datasets/test-dataset/tables/test-table"
```

- `--data-source-entity`: The Dataplex entity that contains the data for the data documentation scan, of…
- `--data-source-resource`: Fully-qualified service resource name of the cloud resource that contains the…
- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…

Flags: `--async`, `--custom-instructions`, `--description`, `--display-name`, `--enable-catalog-publishing`, `--labels`, `--on-demand`, `--one-time`, `--schedule`, `--sql-dialect`, `--ttl-after-scan-completion`, `--validate-only`

### `data-profile`  ⚠️ write

Create a Dataplex data profile scan job.

```bash
gcloud dataplex datascans create data-profile DATASCAN (--data-source-entity \| --data-source-resource)
gcloud dataplex datascans create data-profile data-profile-datascan --project=test-project --location=us-central1 --data-source-resource="//bigquery.googleapis.com/projects/test-project/datasets/test-dataset/tables/test-table"
```

- `--data-source-entity`: Dataplex entity that contains the data for the data profile scan, of the form:…
- `--data-source-resource`: Fully-qualified service resource name of the cloud resource that contains the…
- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…

Flags: `--async`, `--data-profile-spec-file`, `--description`, `--display-name`, `--enable-catalog-publishing`, `--exclude-field-names`, `--export-results-table`, `--include-field-names`, `--incremental-field`, `--labels`, `--mode`, `--on-demand`, `--one-time`, `--row-filter`, `--sampling-percent`, `--schedule`, `--service-account`, `--ttl-after-scan-completion`, `--use-user-credential`, `--validate-only`

### `data-quality`  ⚠️ write

Create a Dataplex data quality scan job.

```bash
gcloud dataplex datascans create data-quality DATASCAN --data-quality-spec-file (--data-source-entity \| --data-source-resource)
gcloud dataplex datascans create data-quality data-quality-datascan --project=test-project --location=us-central1 --data-source-resource="//bigquery.googleapis.com/projects/test-project/datasets/test-dataset/tables/test-table" --data-quality-spec-file="data-quality-spec.json"
```

- `--data-source-entity`: Dataplex entity that contains the data for the data quality scan, of the form:…
- `--data-source-resource`: Fully-qualified service resource name of the cloud resource that contains the…
- `--data-quality-spec-file`: Path to the JSON/YAML file containing the spec for the data quality scan. The…
- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…

Flags: `--async`, `--description`, `--display-name`, `--incremental-field`, `--labels`, `--on-demand`, `--one-time`, `--schedule`, `--service-account`, `--ttl-after-scan-completion`, `--use-user-credential`, `--validate-only`
