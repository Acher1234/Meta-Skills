# `gcloud recommender recommendations`

Manage Cloud resource recommendations. Back to [index](index.md).

### `describe`

Describe a recommendation for a Cloud project.

```bash
gcloud recommender recommendations describe RECOMMENDATION (--billing-account \| --folder \| --organization \| --project) --location --recommender
```

- `--location`: Location
- `--billing-account`: The Google Cloud Platform billing account ID to use for this invocation.
- `--folder`: The Google Cloud Platform folder ID to use for this invocation.
- `--organization`: The Google Cloud Platform organization ID to use for this invocation.
- `--project`: The Google Cloud Platform project ID. Overrides the default *core/project*…

Flags: `--recommender`

### `list`

List operations for a recommendation.

```bash
gcloud recommender recommendations list (--billing-account \| --folder \| --organization \| --project) --location --recommender
gcloud recommender recommendations list --project=project-id --location=global --recommender=google.compute.instance.MachineTypeRecommender
```

- `--location`: Location to list recommendations for.
- `--billing-account`: The Google Cloud Platform billing account ID to use for this invocation.
- `--folder`: The Google Cloud Platform folder ID to use for this invocation.
- `--organization`: The Google Cloud Platform organization ID to use for this invocation.
- `--project`: The Google Cloud Platform project ID. Overrides the default *core/project*…

Flags: `--filter`, `--limit`, `--page-size`, `--recommender`, `--sort-by`, `--uri`

### `mark-claimed`  ⚠️ write

Mark a recommendation's state as CLAIMED.

```bash
gcloud recommender recommendations mark-claimed RECOMMENDATION (--billing-account \| --folder \| --organization \| --project) --etag --location --recommender
```

- `--location`: Location
- `--billing-account`: The Google Cloud Platform billing account ID to use for this invocation.
- `--etag`: Etag of a recommendation
- `--folder`: The Google Cloud Platform folder ID to use for this invocation.
- `--organization`: The Google Cloud Platform organization ID to use for this invocation.

Flags: `--project`, `--recommender`, `--state-metadata`

### `mark-dismissed`  ⚠️ write

Mark recommendation's state as DISMISSED.

```bash
gcloud recommender recommendations mark-dismissed RECOMMENDATION (--billing-account \| --folder \| --organization \| --project) --etag --location --recommender
```

- `--location`: Location
- `--billing-account`: The Google Cloud Platform billing account ID to use for this invocation.
- `--etag`: Etag of a recommendation
- `--folder`: The Google Cloud Platform folder ID to use for this invocation.
- `--organization`: The Google Cloud Platform organization ID to use for this invocation.

Flags: `--project`, `--recommender`

### `mark-failed`  ⚠️ write

Mark a recommendation's state as FAILED.

```bash
gcloud recommender recommendations mark-failed RECOMMENDATION (--billing-account \| --folder \| --organization \| --project) --etag --location --recommender
gcloud recommender recommendations mark-failed abcd-1234 --project=project-id --location=global --recommender=google.compute.instance.MachineTypeRecommender --etag=abc123 --state-metadata=key1=value1,key2=value2
```

- `--location`: Location.
- `--billing-account`: The Google Cloud Platform billing account ID to use for this invocation.
- `--folder`: The Google Cloud Platform folder ID to use for this invocation.
- `--organization`: The Google Cloud Platform organization ID to use for this invocation.
- `--project`: The Google Cloud Platform project ID. Overrides the default *core/project*…

Flags: `--etag`, `--recommender`, `--state-metadata`

### `mark-succeeded`  ⚠️ write

Mark a recommendation's state as SUCCEEDED.

```bash
gcloud recommender recommendations mark-succeeded RECOMMENDATION (--billing-account \| --folder \| --organization \| --project) --etag --location --recommender
gcloud recommender recommendations mark-succeeded abcd-1234 --project=project-id --location=global --recommender=google.compute.instance.MachineTypeRecommender --etag=abc123 --state-metadata=key1=value1,key2=value2
```

- `--location`: Location
- `--billing-account`: The Google Cloud Platform billing account ID to use for this invocation.
- `--folder`: The Google Cloud Platform folder ID to use for this invocation.
- `--organization`: The Google Cloud Platform organization ID to use for this invocation.
- `--project`: The Google Cloud Platform project ID. Overrides the default *core/project*…

Flags: `--etag`, `--recommender`, `--state-metadata`
