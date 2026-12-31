# `gcloud deploy releases`

Create and manage Release resources for Cloud Deploy. Back to [index](index.md).

### `abandon`  ⚠️ write

Abandons a release.

```bash
gcloud deploy releases abandon RELEASE
gcloud deploy releases abandon test-release --delivery-pipeline=test-pipeline --region=us-central1
```

- `--region`: The Cloud region for the release. Alternatively, set the property…
- `--delivery-pipeline`: The delivery pipeline associated with the release. Alternatively, set the…

### `create`  ⚠️ write

Creates a new release, delivery pipeline qualified.

```bash
gcloud deploy releases create RELEASE
gcloud deploy releases create my-release --source=`gs://bucket/object.zip` --delivery-pipeline=my-pipeline --region=us-central1
gcloud deploy releases create my-release --delivery-pipeline=my-pipeline --region=us-central1 --to-target=prod
```

- `--region`: The Cloud region for the release. Alternatively, set the property…
- `--source`: The location of the source that contains skaffold.yaml. The location can be a…
- `--delivery-pipeline`: The delivery pipeline associated with the release. Alternatively, set the…
- `--to-target`: Specifies a target to deliver into upon release creation

Flags: `--annotations`, `--build-artifacts`, `--deploy-parameters`, `--description`, `--disable-initial-rollout`, `--docker-version`, `--enable-initial-rollout`, `--from-k8s-manifest`, `--from-run-manifest`, `--gcs-source-staging-dir`, `--helm-version`, `--ignore-file`, `--images`, `--initial-rollout-annotations`, `--initial-rollout-labels`, `--initial-rollout-phase-id`, `--kpt-version`, `--kubectl-version`, `--kustomize-version`, `--labels` (+3 more: `--help`)

### `describe`

Show details about a release.

```bash
gcloud deploy releases describe RELEASE
gcloud deploy releases describe test-release --delivery-pipeline=test-pipeline --region=us-central1
```

- `--region`: Location of the release. To set the `region` attribute: * provide the argument…
- `--delivery-pipeline`: The name of the Cloud Deploy delivery pipeline. To set the `delivery-pipeline`…

### `list`

List releases.

```bash
gcloud deploy releases list
gcloud deploy releases list --delivery-pipeline=test-pipeline --region=us-central1
```

- `--region`: Location of the delivery_pipeline. To set the `region` attribute: * provide…
- `--delivery-pipeline`: ID of the delivery_pipeline or fully qualified identifier for the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `promote`  ⚠️ write

Promotes a release from one target (source), to another (destination).

```bash
gcloud deploy releases promote --release
gcloud deploy releases promote --release=test-release --delivery-pipeline=test-pipeline --region=us-central1 --to-target=prod
```

- `--release`: ID of the release or fully qualified identifier for the release. To set the…
- `--region`: The Cloud region for the release. Alternatively, set the property…
- `--delivery-pipeline`: The delivery pipeline associated with the release. Alternatively, set the…
- `--to-target`: Destination target to promote into.

Flags: `--annotations`, `--labels`, `--override-deploy-policies`, `--rollout-id`, `--starting-phase-id`
