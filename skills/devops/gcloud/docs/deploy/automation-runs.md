# `gcloud deploy automation-runs`

Manages AutomationRuns resources for Cloud Deploy. Back to [index](index.md).

### `cancel`  ⚠️ write

Cancels a Cloud Deploy Automation Run.

```bash
gcloud deploy automation-runs cancel AUTOMATION_RUN
gcloud deploy automation-runs cancel test-run --delivery-pipeline=test-pipeline
```

- `--region`: The Cloud region for the automation_run. Alternatively, set the property…
- `--delivery-pipeline`: The delivery pipeline associated with the automation_run. Alternatively, set…

### `describe`

Show details for an Automation Run.

```bash
gcloud deploy automation-runs describe AUTOMATION_RUN
gcloud deploy automation-runs describe test-automationrun --delivery-pipeline=test-pipeline --region=us-central1
```

- `--region`: Location of the automation run. To set the `region` attribute: * provide the…
- `--delivery-pipeline`: The name of the Cloud Deploy delivery pipeline. To set the `delivery-pipeline`…

### `list`

List the Automation Runs.

```bash
gcloud deploy automation-runs list
gcloud deploy automation-runs list --delivery-pipeline=test-pipeline --region=us-central1
```

- `--region`: Location of the delivery_pipeline. To set the `region` attribute: * provide…
- `--delivery-pipeline`: ID of the delivery_pipeline or fully qualified identifier for the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
