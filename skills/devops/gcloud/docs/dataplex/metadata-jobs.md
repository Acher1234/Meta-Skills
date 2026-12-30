# `gcloud dataplex metadata-jobs`

Manage Dataplex metadata jobs. Back to [index](index.md).

### `cancel`  ⚠️ write

Cancel a Metadata Job run.

```bash
gcloud dataplex metadata-jobs cancel METADATA_JOB
gcloud dataplex metadata-jobs cancel test-metadata-job --location=us-central1 --project=test-project
```

- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…

### `create`  ⚠️ write

Create a Dataplex Metadata Job.

```bash
gcloud dataplex metadata-jobs create [METADATA_JOB] --type
gcloud dataplex metadata-jobs create my-metadata-job --location=us-central --project=test-project
gcloud dataplex metadata-jobs create my-metadata-job --location=us-central --project=test-project
```

- `--type`: Type. _TYPE_ must be one of: *EXPORT*::: A Metadata Export Job will export…
- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…

Flags: `--async`, `--export-aspect-types`, `--export-entry-groups`, `--export-entry-types`, `--export-organization-level`, `--export-output-path`, `--export-projects`, `--import-aspect-sync-mode`, `--import-aspect-types`, `--import-entry-groups`, `--import-entry-link-types`, `--import-entry-sync-mode`, `--import-entry-types`, `--import-glossaries`, `--import-log-level`, `--import-referenced-entry-scopes`, `--import-source-create-time`, `--import-source-storage-uri`, `--labels`, `--validate-only`

### `describe`

Describe a Metadata Job.

```bash
gcloud dataplex metadata-jobs describe METADATA_JOB
gcloud dataplex metadata-jobs describe test-metadata-job --location=us-central1 --project=test-project
```

- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…

### `list`

List Metadata Job resources under a project.

```bash
gcloud dataplex metadata-jobs list
gcloud dataplex metadata-jobs list --location=us-central1 --project=test-dataplex
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
