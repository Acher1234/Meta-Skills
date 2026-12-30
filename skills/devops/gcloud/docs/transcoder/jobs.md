# `gcloud transcoder jobs`

Manage Cloud Transcoder jobs. Back to [index](index.md).

### `create`  ⚠️ write

Create Transcoder jobs.

```bash
gcloud transcoder jobs create
gcloud transcoder jobs create --location=us-central1 --input-uri="gs://bucket/input.mp4" --output-uri="gs://bucket/output/"
gcloud transcoder jobs create --location=us-central1 --input-uri="gs://bucket/input.mp4" --output-uri="gs://bucket/output/" --template-id=my-template
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--input-uri`: Google Cloud Storage URI. This value will override input URI in job config.
- `--output-uri`: Google Cloud Storage directory URI (followed by a trailing forward slash).…
- `--template-id`: Job template id.

Flags: `--batch-mode-priority`, `--file`, `--json`, `--labels`, `--mode`, `--optimization`

### `delete`  ⚠️ write

Delete transcoder jobs.

```bash
gcloud transcoder jobs delete JOB_NAME
gcloud transcoder jobs delete JOB_NAME --location=us-central1
```

- `--location`: Transcoder location for resources To set the `location` attribute: * provide…

### `describe`

Describe transcoder jobs.

```bash
gcloud transcoder jobs describe JOB_NAME
gcloud transcoder jobs describe JOB_NAME --location=us-central1
```

- `--location`: Transcoder location for resources To set the `location` attribute: * provide…

### `list`

List transcoder jobs.

```bash
gcloud transcoder jobs list
gcloud transcoder jobs list --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
