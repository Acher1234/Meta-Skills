# `gcloud ai custom-jobs`

Manage Vertex AI custom jobs. Back to [index](index.md).

### `cancel`  ⚠️ write

Cancel a running custom job.

```bash
gcloud ai custom-jobs cancel CUSTOM_JOB
```

- `--region`: Cloud region for the custom job. To set the `region` attribute: * provide the…

### `create`  ⚠️ write

Create a new custom job.

```bash
gcloud ai custom-jobs create --display-name
```

- `--display-name`: Display name of the custom job to create.
- `--region`: ID of the region or fully qualified identifier for the region. To set the…

Flags: `--args`, `--command`, `--config`, `--enable-dashboard-access`, `--enable-web-access`, `--kms-key`, `--kms-keyring`, `--kms-location`, `--kms-project`, `--labels`, `--network`, `--persistent-resource-id`, `--python-package-uris`, `--service-account`, `--worker-pool-spec`

### `describe`

Get detailed information about the custom job by given id.

```bash
gcloud ai custom-jobs describe CUSTOM_JOB
```

- `--region`: Cloud region for the custom job. To set the `region` attribute: * provide the…

### `list`

Lists the existing custom jobs.

```bash
gcloud ai custom-jobs list
```

- `--region`: ID of the region or fully qualified identifier for the region. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `local-run`  ⚠️ write

Run a custom training locally.

```bash
gcloud ai custom-jobs local-run ARGS --executor-image-uri
gcloud ai custom-jobs local-run --python-module=my_training.task --executor-image-uri=gcr.io/my/image --requirements=pandas,scipy>=1.3.0
gcloud ai custom-jobs local-run --script=my_training/task.py --executor-image-uri=gcr.io/my/image --gpu
```

- `--executor-image-uri`: URI or ID of the container image in either the Container Registry or local…
- `--python-module`: Name of the python module to execute, in 'trainer.train' or 'train' format.…
- `--requirements`: Python dependencies from PyPI to be used when running the application. If this…
- `--script`: The relative path of the file to execute. Accepets a Python file or an…
- `--gpu`: Enable to use GPU.

Flags: `--extra-dirs`, `--extra-packages`, `--local-package-path`, `--output-image-uri`, `--service-account-key-file`

### `stream-logs`  ⚠️ write

Show stream logs from a running custom job.

```bash
gcloud ai custom-jobs stream-logs CUSTOM_JOB
```

- `--region`: Cloud region for the custom job. To set the `region` attribute: * provide the…

Flags: `--allow-multiline-logs`, `--polling-interval`, `--task-name`
