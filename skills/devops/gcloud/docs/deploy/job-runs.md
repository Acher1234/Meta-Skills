# `gcloud deploy job-runs`

Manages job runs resources for Cloud Deploy. Back to [index](index.md).

### `describe`

Show details for a job run.

```bash
gcloud deploy job-runs describe JOB_RUN
gcloud deploy job-runs describe test-jobrun --delivery-pipeline=test-pipeline --release=test-release --rollout=test-rollout --region=us-central1
```

- `--region`: Location of the job run. To set the `region` attribute: * provide the argument…
- `--delivery-pipeline`: The name of the Cloud Deploy delivery pipeline. To set the `delivery-pipeline`…
- `--release`: The name of the Cloud Deploy release. To set the `release` attribute: *…
- `--rollout`: The name of the Cloud Deploy rollout. To set the `rollout` attribute: *…

### `list`

List the job runs.

```bash
gcloud deploy job-runs list --rollout
gcloud deploy job-runs list --delivery-pipeline=test-pipeline --release=test-release --rollout=test-rollout --region=us-central1
```

- `--rollout`: ID of the rollout or fully qualified identifier for the rollout. To set the…
- `--region`: Location of the rollout. To set the `region` attribute: * provide the argument…
- `--delivery-pipeline`: The name of the Cloud Deploy delivery pipeline. To set the `delivery-pipeline`…
- `--release`: The name of the Cloud Deploy release. To set the `release` attribute: *…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `terminate`  ⚠️ write

Terminates a Cloud Deploy job run.

```bash
gcloud deploy job-runs terminate JOB_RUN
gcloud deploy job-runs terminate test-jobrun --delivery-pipeline=test-pipeline --release=test-release --rollout=test-rollout --region=us-central1
```

- `--region`: The Cloud region for the job_run. Alternatively, set the property…
- `--delivery-pipeline`: The delivery pipeline associated with the job_run. Alternatively, set the…
- `--release`: The release associated with the job_run. To set the `release` attribute: *…
- `--rollout`: The rollout associated with the job_run. To set the `rollout` attribute: *…

Flags: `--override-deploy-policies`
