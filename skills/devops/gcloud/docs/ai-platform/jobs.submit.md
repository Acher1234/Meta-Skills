# `gcloud ai-platform jobs submit`

AI Platform Jobs submit commands. Back to [index](index.md).

### `prediction`  ⚠️ write

Start an AI Platform batch prediction job.

```bash
gcloud ai-platform jobs submit prediction JOB --data-format --input-paths (--model \| --model-dir) --output-path --region
```

- `--region`: The Compute Engine region to run the job in.
- `--data-format`: Data format of the input files. _DATA_FORMAT_ must be one of: *text*::: Text…
- `--input-paths`: Cloud Storage paths to the instances to run prediction on. Wildcards (```*```)…
- `--model`: Name of the model to use for prediction.
- `--model-dir`: Cloud Storage location where the model files are located.

Flags: `--batch-size`, `--labels`, `--max-worker-count`, `--output-path`, `--runtime-version`, `--signature-name`, `--version`

### `training`  ⚠️ write

Submit an AI Platform training job.

```bash
gcloud ai-platform jobs submit training JOB USER_ARGS
```

- `--region`: Region of the machine learning training job to submit. If not specified, you…

Flags: `--async`, `--config`, `--enable-web-access`, `--job-dir`, `--kms-key`, `--kms-keyring`, `--kms-location`, `--kms-project`, `--labels`, `--master-accelerator`, `--master-image-uri`, `--master-machine-type`, `--module-name`, `--package-path`, `--packages`, `--parameter-server-accelerator`, `--parameter-server-count`, `--parameter-server-image-uri`, `--parameter-server-machine-type`, `--python-version` (+10 more: `--help`)
