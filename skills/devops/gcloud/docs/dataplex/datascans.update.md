# `gcloud dataplex datascans update`

Manage Dataplex Datascans updation. Back to [index](index.md).

### `data-discovery`  ⚠️ write

Update a Dataplex data discovery scan job.

```bash
gcloud dataplex datascans update data-discovery DATASCAN
gcloud dataplex datascans update data-discovery data-discovery-datascan --project=test-project --location=us-central1 --description="Description is updated."
```

- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…
- `--description`: Description of the data discovery scan

Flags: `--async`, `--bigquery-publishing-connection`, `--bigquery-publishing-dataset-location`, `--bigquery-publishing-dataset-project`, `--bigquery-publishing-table-type`, `--csv-delimiter`, `--csv-disable-type-inference`, `--csv-encoding`, `--csv-header-row-count`, `--csv-quote-character`, `--display-name`, `--json-disable-type-inference`, `--json-encoding`, `--labels`, `--on-demand`, `--schedule`, `--storage-exclude-patterns`, `--storage-include-patterns`, `--validate-only`

### `data-documentation`  ⚠️ write

Update a Dataplex data documentation scan job.

```bash
gcloud dataplex datascans update data-documentation DATASCAN
gcloud dataplex datascans update data-documentation data-documentation-datascan --project=test-project --location=us-central1 --description="new description"
```

- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…
- `--description`: Description of the data documentation scan.

Flags: `--async`, `--custom-instructions`, `--display-name`, `--enable-catalog-publishing`, `--labels`, `--on-demand`, `--one-time`, `--schedule`, `--sql-dialect`, `--ttl-after-scan-completion`, `--validate-only` (+1 more: `--help`)

### `data-profile`  ⚠️ write

Update a Dataplex data profile scan job.

```bash
gcloud dataplex datascans update data-profile DATASCAN
gcloud dataplex datascans update data-profile data-profile-datascan --project=test-project --location=us-central1 --description="Description is updated."
```

- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…
- `--description`: Description of the data profile scan

Flags: `--async`, `--data-profile-spec-file`, `--display-name`, `--enable-catalog-publishing`, `--exclude-field-names`, `--include-field-names`, `--labels`, `--mode`, `--on-demand`, `--row-filter`, `--sampling-percent`, `--schedule`, `--validate-only`

### `data-quality`  ⚠️ write

Update a Dataplex data quality scan job.

```bash
gcloud dataplex datascans update data-quality DATASCAN
gcloud dataplex datascans update data-quality data-quality-datascan --project=test-project --location=us-central1 --description="Description is updated."
```

- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…
- `--description`: Description of the data quality scan

Flags: `--async`, `--data-quality-spec-file`, `--display-name`, `--labels`, `--on-demand`, `--schedule`, `--validate-only`
