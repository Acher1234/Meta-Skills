# `gcloud workbench executions`

Workbench executions command group. Back to [index](index.md).

### `create`  ⚠️ write

Create a Workbench execution.

```bash
gcloud workbench executions create (--direct-content) --display-name --gcs-output-uri --service-account --region
gcloud workbench executions create --display-name=my-execution --gcs-notebook-uri=gs://my-bucket/my-notebook.ipynb --service-account=my-service-account@my-project.iam.gserviceaccount.com --gcs-output-uri=gs://my-bucket/results --region=us-central1 --machine-type=n1-standard-4
```

- `--region`: ID of the region or fully qualified identifier for the region. To set the…
- `--direct-content`: The direct notebook content as IPYNB. This can be a local filepath to an…
- `--display-name`: The display name of the execution.
- `--service-account`: The service account to run the execution as
- `--gcs-output-uri`: The Cloud Storage location to upload notebook execution results to. Format:…

Flags: `--accelerator-count`, `--accelerator-type`, `--async`, `--disk-size-gb`, `--disk-type`, `--enable-internet-access`, `--execution-timeout`, `--gcs-notebook-uri`, `--generation`, `--kernel-name`, `--kms-key`, `--kms-keyring`, `--kms-location`, `--kms-project`, `--machine-type`, `--network`, `--subnetwork`, `--subnetwork-region`

### `delete`  ⚠️ write

Delete an execution.

```bash
gcloud workbench executions delete EXECUTION
gcloud workbench executions delete my-execution --region=us-central1
```

- `--region`: Cloud region for the notebook execution job. To set the `region` attribute: *…

Flags: `--async`

### `describe`

Describe an execution.

```bash
gcloud workbench executions describe EXECUTION
gcloud workbench executions describe my-execution --region=us-central1
```

- `--region`: Cloud region for the notebook execution job. To set the `region` attribute: *…

### `list`

List your notebook execution jobs.

```bash
gcloud workbench executions list --region
gcloud workbench executions list --region=us-central1
```

- `--region`: ID of the region or fully qualified identifier for the region. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
