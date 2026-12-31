# `gcloud colab executions`

Manage Colab Enterprise notebook execution jobs. Back to [index](index.md).

### `create`  ⚠️ write

Create an execution.

```bash
gcloud colab executions create (--direct-content) --display-name --gcs-output-uri --notebook-runtime-template (--service-account \| --user-email)
gcloud colab executions create --display-name=my-execution --runtime-template=my-runtime-template-id --gcs-notebook-uri=gs://my-bucket/my-notebook.ipynb --service-account=my-service-account@my-project.iam.gserviceaccount.com --gcs-output-uri=gs://my-bucket/results --region=us-central1
```

- `--direct-content`: The direct notebook content as IPYNB. This can be a local filepath to an…
- `--notebook-runtime-template`: ID of the notebook runtime template or fully qualified identifier for the…
- `--user-email`: The user email to run the execution as. This requires the provided runtime…
- `--display-name`: The display name of the execution.
- `--service-account`: The service account to run the execution as.

Flags: `--async`, `--commit-sha`, `--dataform-repository-name`, `--execution-timeout`, `--gcs-notebook-uri`, `--gcs-output-uri`, `--generation`, `--region`

### `delete`  ⚠️ write

Delete an execution.

```bash
gcloud colab executions delete EXECUTION
gcloud colab executions delete my-execution --region=us-central1
```

- `--region`: Cloud region for the notebook execution job. To set the `region` attribute: *…

Flags: `--async`

### `describe`

Describe an execution.

```bash
gcloud colab executions describe EXECUTION
gcloud colab executions describe my-execution --region=us-central1
```

- `--region`: Cloud region for the notebook execution job. To set the `region` attribute: *…

### `list`

List your Colab Enterprise notebook execution jobs.

```bash
gcloud colab executions list
gcloud colab executions list --region=us-central1
```

- `--region`: ID of the region or fully qualified identifier for the region. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
