# `gcloud deploy automations`

Manages Automations resources for Cloud Deploy. Back to [index](index.md).

### `delete`  ⚠️ write

Deletes a Cloud Deploy Automation.

```bash
gcloud deploy automations delete AUTOMATION
gcloud deploy automations delete test-automation --delivery-pipeline=test-pipeline --region=us-central1
```

- `--region`: The Cloud region for the automation. Alternatively, set the property…
- `--delivery-pipeline`: The delivery pipeline associated with the automation. Alternatively, set the…

### `describe`

Show details for an Automation.

```bash
gcloud deploy automations describe AUTOMATION
gcloud deploy automations describe test-automation --delivery-pipeline=test-pipeline --region=us-central1
```

- `--region`: Location of the automation. To set the `region` attribute: * provide the…
- `--delivery-pipeline`: The name of the Cloud Deploy delivery pipeline. To set the `delivery-pipeline`…

### `export`

Returns the YAML definition of the specified Automation.

```bash
gcloud deploy automations export AUTOMATION
gcloud deploy automations export test-automation --delivery-pipeline=test-pipeline --region=us-central1
```

- `--region`: The Cloud region for the automation. Alternatively, set the property…
- `--delivery-pipeline`: The delivery pipeline associated with the automation. Alternatively, set the…

Flags: `--destination`

### `list`

List the Automations.

```bash
gcloud deploy automations list
gcloud deploy automations list --delivery-pipeline=test-pipeline --region=us-central1
```

- `--region`: Location of the delivery_pipeline. To set the `region` attribute: * provide…
- `--delivery-pipeline`: ID of the delivery_pipeline or fully qualified identifier for the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
