# `gcloud alloydb clusters`

Provide commands for managing AlloyDB clusters. Back to [clusters](../clusters.md).

### `export`

Export data from an AlloyDB cluster to Google Cloud Storage.

```bash
gcloud alloydb clusters export CLUSTER --database (--gcs-uri) --region
gcloud alloydb clusters export my-cluster --region=us-central1 --database=my-database --gcs-uri=gs://my-bucket/my-export-file-path --csv --select-query="SELECT * FROM my-table"
```

- `--region`: Regional location (e.g. `asia-east1`, `us-east1`). See the full list of…
- `--database`: Database name.
- `--gcs-uri`: Path to the Google Cloud Storage file to which export has to be done.
- `--csv`: Specifies destination file type.
- `--select-query`: Select query to be used for export.

Flags: `--async`, `--clean-target-objects`, `--escape-character`, `--field-delimiter`, `--if-exist-target-objects`, `--quote-character`, `--schema-only`, `--sql`, `--tables`
