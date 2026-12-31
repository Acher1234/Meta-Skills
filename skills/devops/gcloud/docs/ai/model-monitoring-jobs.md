# `gcloud ai model-monitoring-jobs`

Manage Vertex AI model monitoring jobs. Back to [index](index.md).

### `create`  ⚠️ write

Create a new Vertex AI model monitoring job.

```bash
gcloud ai model-monitoring-jobs create --display-name --emails --endpoint --prediction-sampling-rate
gcloud ai model-monitoring-jobs create --project=example --region=us-central1 --display-name=my_monitoring_job --emails=a@gmail.com,b@gmail.com --endpoint=123 --prediction-sampling-rate=0.2
gcloud ai model-monitoring-jobs create --project=example --region=us-central1 --display-name=my_monitoring_job --emails=a@gmail.com,b@gmail.com --endpoint=123 --prediction-sampling-rate=0.2 --feature-thresholds=feat1=0.1,feat2=0.2,feat3=0.2,feat4=0.3
```

- `--display-name`: Display name of the model deployment monitoring job.
- `--emails`: Comma-separated email address list. e.g. --emails=a@gmail.com,b@gmail.com
- `--endpoint`: Id of the endpoint.
- `--prediction-sampling-rate`: Prediction sampling rate.
- `--region`: ID of the region or fully qualified identifier for the region. To set the…

Flags: `--analysis-instance-schema`, `--anomaly-cloud-logging`, `--bigquery-uri`, `--data-format`, `--dataset`, `--feature-attribution-thresholds`, `--feature-thresholds`, `--gcs-uris`, `--kms-key`, `--kms-keyring`, `--kms-location`, `--kms-project`, `--labels`, `--log-ttl`, `--monitoring-config-from-file`, `--monitoring-frequency`, `--notification-channels`, `--predict-instance-schema`, `--sample-predict-request`, `--target-field` (+1 more: `--help`)

### `delete`  ⚠️ write

Delete an existing Vertex AI model deployment monitoring job.

```bash
gcloud ai model-monitoring-jobs delete MONITORING_JOB
gcloud ai model-monitoring-jobs delete 123 --project=example --region=us-central1
```

- `--region`: Cloud region for the monitoring_job. To set the `region` attribute: * provide…

### `describe`

Get detailed model deployment monitoring job information about the given job id.

```bash
gcloud ai model-monitoring-jobs describe MONITORING_JOB
gcloud ai model-monitoring-jobs describe 123 --project=example --region=us-central1
```

- `--region`: Cloud region for the monitoring_job. To set the `region` attribute: * provide…

### `list`

List the model deployment monitoring jobs of the given project and region.

```bash
gcloud ai model-monitoring-jobs list
gcloud ai model-monitoring-jobs list --project=example --region=us-central1
```

- `--region`: ID of the region or fully qualified identifier for the region. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `pause`  ⚠️ write

Pause a running Vertex AI model deployment monitoring job.

```bash
gcloud ai model-monitoring-jobs pause MONITORING_JOB
gcloud ai model-monitoring-jobs pause 123 --project=example --region=us-central1
```

- `--region`: Cloud region for the monitoring_job. To set the `region` attribute: * provide…

### `resume`  ⚠️ write

Resume a paused Vertex AI model deployment monitoring job.

```bash
gcloud ai model-monitoring-jobs resume MONITORING_JOB
gcloud ai model-monitoring-jobs resume 123 --project=example --region=us-central1
```

- `--region`: Cloud region for the monitoring_job. To set the `region` attribute: * provide…

### `update`  ⚠️ write

Update an Vertex AI model deployment monitoring job.

```bash
gcloud ai model-monitoring-jobs update MONITORING_JOB
gcloud ai model-monitoring-jobs update 123 --display-name=new-name --project=example --region=us-central1
```

- `--region`: Cloud region for the monitoring_job. To set the `region` attribute: * provide…
- `--display-name`: Display name of the model deployment monitoring job.

Flags: `--analysis-instance-schema`, `--anomaly-cloud-logging`, `--emails`, `--feature-attribution-thresholds`, `--feature-thresholds`, `--log-ttl`, `--monitoring-config-from-file`, `--monitoring-frequency`, `--notification-channels`, `--prediction-sampling-rate` (+3 more: `--help`)
