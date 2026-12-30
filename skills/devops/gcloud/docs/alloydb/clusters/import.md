# `gcloud alloydb clusters`

Provide commands for managing AlloyDB clusters. Back to [clusters](../clusters.md).

### `import`  ⚠️ write

Import data into an AlloyDB cluster from Google Cloud Storage.

```bash
gcloud alloydb clusters import CLUSTER (--gcs-uri) --region
gcloud alloydb clusters import my-cluster --region=us-central1 --database=my-database --gcs-uri=gs://my-bucket/source-file-path --sql --user=my-user"
```

- `--region`: Regional location (e.g. `asia-east1`, `us-east1`). See the full list of…
- `--gcs-uri`: Path to the Google Cloud Storage file from which import has to be done.
- `--database`: Database name.
- `--sql`: Specify source file type.
- `--user`: Database user for the import.

Flags: `--async`, `--columns`, `--csv`, `--escape-character`, `--field-delimiter`, `--quote-character`, `--table`
