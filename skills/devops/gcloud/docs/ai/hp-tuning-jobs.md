# `gcloud ai hp-tuning-jobs`

Manage Vertex AI hyperparameter tuning jobs. Back to [index](index.md).

### `cancel`  ⚠️ write

Cancel a running hyperparameter tuning job.

```bash
gcloud ai hp-tuning-jobs cancel HPTUNING_JOB
```

- `--region`: Cloud region for the hyperparameter tuning job. To set the `region` attribute:…

### `create`  ⚠️ write

Create a hyperparameter tuning job.

```bash
gcloud ai hp-tuning-jobs create --config --display-name
gcloud ai hp-tuning-jobs create --region=us-central1 --project=example --config=config.yaml --display-name=test
```

- `--config`: Path to the job configuration file. This file should be a YAML document…
- `--display-name`: Display name of the hyperparameter tuning job to create.
- `--region`: ID of the region or fully qualified identifier for the region. To set the…

Flags: `--algorithm`, `--enable-dashboard-access`, `--enable-web-access`, `--kms-key`, `--kms-keyring`, `--kms-location`, `--kms-project`, `--labels`, `--max-trial-count`, `--network`, `--parallel-trial-count`, `--service-account`

### `describe`

Get detail information about the hyperparameter tuning job by given id.

```bash
gcloud ai hp-tuning-jobs describe HPTUNING_JOB
```

- `--region`: Cloud region for the hyperparameter tuning job. To set the `region` attribute:…

### `list`

List existing hyperparameter tuning jobs.

```bash
gcloud ai hp-tuning-jobs list
gcloud ai hp-tuning-jobs list --project=example --region=us-central1
```

- `--region`: ID of the region or fully qualified identifier for the region. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `stream-logs`  ⚠️ write

Stream logs from a running Vertex AI hyperparameter tuning job.

```bash
gcloud ai hp-tuning-jobs stream-logs HPTUNING_JOB
```

- `--region`: Cloud region for the hyperparameter tuning job. To set the `region` attribute:…

Flags: `--allow-multiline-logs`, `--polling-interval`, `--task-name`
