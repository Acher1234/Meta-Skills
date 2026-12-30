# `gcloud ai tuning-jobs`

Manage Vertex AI tuning jobs. Back to [index](index.md).

### `cancel`  ⚠️ write

Cancel a running tuning job.

```bash
gcloud ai tuning-jobs cancel TUNING_JOB
```

- `--region`: Cloud region for the tuning job. To set the `region` attribute: * provide the…

### `create`  ⚠️ write

Create a supervised fine-tuning job.

```bash
gcloud ai tuning-jobs create --source-model --training-dataset-uri
```

- `--source-model`: The base model to tune, e.g. ``gemini-1.0-pro-002`` or…
- `--training-dataset-uri`: Cloud Storage URI of the training dataset. The dataset must be formatted as a…
- `--region`: ID of the region or fully qualified identifier for the region. To set the…

Flags: `--adapter-size`, `--description`, `--epoch-count`, `--export-last-checkpoint-only`, `--kms-key`, `--kms-keyring`, `--kms-location`, `--kms-project`, `--labels`, `--learning-rate-multiplier`, `--service-account`, `--tuned-model-display-name`, `--validation-dataset-uri`

### `describe`

Get detail information about the tuning job by given id.

```bash
gcloud ai tuning-jobs describe TUNING_JOB
```

- `--region`: Cloud region for the tuning job. To set the `region` attribute: * provide the…

### `list`

List existing tuning jobs.

```bash
gcloud ai tuning-jobs list
gcloud ai tuning-jobs list --project=example --region=us-central1
```

- `--region`: ID of the region or fully qualified identifier for the region. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
