# `gcloud deploy rollouts`

Create and manage Rollout resources for Cloud Deploy. Back to [index](index.md).

### `advance`  ⚠️ write

Advances a rollout.

```bash
gcloud deploy rollouts advance ROLLOUT
gcloud deploy rollouts advance test-rollout --phase-id=test-phase --delivery-pipeline=test-pipeline --release=test-release --region=us-central1
```

- `--region`: The Cloud region for the rollout. Alternatively, set the property…
- `--phase-id`: Phase ID on a rollout resource
- `--delivery-pipeline`: The delivery pipeline associated with the rollout. Alternatively, set the…
- `--release`: The release associated with the rollout. To set the `release` attribute: *…

Flags: `--override-deploy-policies`

### `approve`  ⚠️ write

Approves a rollout having an Approval state of "Required".

```bash
gcloud deploy rollouts approve ROLLOUT
gcloud deploy rollouts approve test-rollout --delivery-pipeline=test-pipeline --release=test-release --region=us-central1
```

- `--region`: The Cloud region for the rollout. Alternatively, set the property…
- `--delivery-pipeline`: The delivery pipeline associated with the rollout. Alternatively, set the…
- `--release`: The release associated with the rollout. To set the `release` attribute: *…

Flags: `--override-deploy-policies`

### `cancel`  ⚠️ write

Cancel a Rollout.

```bash
gcloud deploy rollouts cancel ROLLOUT
gcloud deploy rollouts cancel test-rollout --delivery-pipeline=test-pipeline --release=test-release --region=us-central1
```

- `--region`: The Cloud region for the rollout. Alternatively, set the property…
- `--delivery-pipeline`: The delivery pipeline associated with the rollout. Alternatively, set the…
- `--release`: The release associated with the rollout. To set the `release` attribute: *…

Flags: `--override-deploy-policies`

### `describe`

Show details for a rollout.

```bash
gcloud deploy rollouts describe ROLLOUT
gcloud deploy rollouts describe test-rollout --delivery-pipeline=test-pipeline --release=test-release --region=us-central1
```

- `--region`: Location of the rollout. To set the `region` attribute: * provide the argument…
- `--delivery-pipeline`: The name of the Cloud Deploy delivery pipeline. To set the `delivery-pipeline`…
- `--release`: The name of the Cloud Deploy release. To set the `release` attribute: *…

### `ignore-job`  ⚠️ write

Ignores a specified job and phase combination on a rollout.

```bash
gcloud deploy rollouts ignore-job ROLLOUT --job-id --phase-id
gcloud deploy rollouts ignore-job test-rollout --job-id=test-job --phase-id=test-phase --delivery-pipeline=test-pipeline --release=test-release --region=us-central1
```

- `--job-id`: Job ID on a rollout resource
- `--phase-id`: Phase ID on a rollout resource
- `--region`: The Cloud region for the rollout. Alternatively, set the property…
- `--delivery-pipeline`: The delivery pipeline associated with the rollout. Alternatively, set the…
- `--release`: The release associated with the rollout. To set the `release` attribute: *…

Flags: `--override-deploy-policies`

### `list`

List the rollouts.

```bash
gcloud deploy rollouts list --release
gcloud deploy rollouts list --delivery-pipeline=test-pipeline --release=test-release --region=us-central1
```

- `--release`: ID of the release or fully qualified identifier for the release. To set the…
- `--region`: Location of the release. To set the `region` attribute: * provide the argument…
- `--delivery-pipeline`: The name of the Cloud Deploy delivery pipeline. To set the `delivery-pipeline`…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `reject`  ⚠️ write

Rejects a rollout having an Approval state of "Required".

```bash
gcloud deploy rollouts reject ROLLOUT
gcloud deploy rollouts reject test-rollout --delivery-pipeline=test-pipeline --release=test-release --region=us-central1
```

- `--region`: The Cloud region for the rollout. Alternatively, set the property…
- `--delivery-pipeline`: The delivery pipeline associated with the rollout. Alternatively, set the…
- `--release`: The release associated with the rollout. To set the `release` attribute: *…

Flags: `--override-deploy-policies`

### `retry-job`  ⚠️ write

Retries a specified job, phase combination on a rollout.

```bash
gcloud deploy rollouts retry-job ROLLOUT --job-id --phase-id
gcloud deploy rollouts retry-job test-rollout --job-id=test-job --phase-id=test-phase --delivery-pipeline=test-pipeline --release=test-release --region=us-central1
```

- `--job-id`: Job ID on a rollout resource
- `--phase-id`: Phase ID on a rollout resource
- `--region`: The Cloud region for the rollout. Alternatively, set the property…
- `--delivery-pipeline`: The delivery pipeline associated with the rollout. Alternatively, set the…
- `--release`: The release associated with the rollout. To set the `release` attribute: *…

Flags: `--override-deploy-policies`
