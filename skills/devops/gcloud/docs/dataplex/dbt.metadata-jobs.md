# `gcloud dataplex dbt metadata-jobs`

Manage Dataplex metadata jobs that ingest dbt-core metadata. Back to [index](index.md).

### `create`  ⚠️ write

Transform dbt-core artifacts and import them into Dataplex Catalog.

```bash
gcloud dataplex dbt metadata-jobs create [METADATA_JOB] --storage-uri
gcloud dataplex dbt metadata-jobs create my-dbt-import --project=my-project                 --location=us-central1                 --artifacts-path=.                 --entry-group=dbt-metadata-ingestion                 --storage-uri=gs://my-bucket/dbt-imports/
gcloud dataplex dbt metadata-jobs create my-dbt-import --project=my-project                 --location=us-central1                 --artifacts-path=gs://my-bucket/dbt-artifacts/                 --entry-group=dbt-metadata-ingestion                 --storage-uri=gs://my-bucket/dbt-imports/
```

- `--storage-uri`: Cloud Storage URI prefix (gs://bucket/path/) the transformed JSONL is uploaded…
- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…
- `--artifacts-path`: Path to the dbt-core artifacts: a local directory, or a Cloud Storage folder…
- `--entry-group`: Short ID of the entry group that receives the dbt entries. Must already exist…

Flags: `--aspects-only`, `--async`, `--include-entry-links`, `--skip-bigquery-link`, `--validate-only`
