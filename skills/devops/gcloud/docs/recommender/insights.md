# `gcloud recommender insights`

Manage Cloud resource insights. Back to [index](index.md).

### `describe`

Describe an insight.

```bash
gcloud recommender insights describe INSIGHT (--billing-account \| --folder \| --organization \| --project) --insight-type --location
gcloud recommender insights describe --insight-type=${INSIGHT_TYPE} --project=${PROJECT} --location=${LOCATION}
```

- `--location`: Location
- `--billing-account`: The Google Cloud Platform billing account ID to use for this invocation.
- `--folder`: The Google Cloud Platform folder ID to use for this invocation.
- `--organization`: The Google Cloud Platform organization ID to use for this invocation.
- `--insight-type`: Insight type to describe insights

Flags: `--project`

### `list`

List insights for a Google Cloud entity.

```bash
gcloud recommender insights list (--billing-account \| --folder \| --organization \| --project) --insight-type --location
gcloud recommender insights list --project=project-id --location=global --insight-type=google.compute.firewall.Insight
```

- `--location`: Location to list insights for.
- `--billing-account`: The Google Cloud Platform billing account ID to use for this invocation.
- `--folder`: The Google Cloud Platform folder ID to use for this invocation.
- `--organization`: The Google Cloud Platform organization ID to use for this invocation.
- `--project`: The Google Cloud Platform project ID. Overrides the default *core/project*…

Flags: `--filter`, `--insight-type`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `mark-accepted`  ⚠️ write

Mark an insight's state as ACCEPTED.

```bash
gcloud recommender insights mark-accepted INSIGHT (--billing-account \| --folder \| --organization \| --project) --etag --insight-type --location
gcloud recommender insights mark-accepted abcd-1234 --project=project-id --location=global --insight-type=google.compute.firewall.Insight --etag=abc123
```

- `--location`: Location
- `--billing-account`: The Google Cloud Platform billing account ID to use for this invocation.
- `--folder`: The Google Cloud Platform folder ID to use for this invocation.
- `--organization`: The Google Cloud Platform organization ID to use for this invocation.
- `--project`: The Google Cloud Platform project ID. Overrides the default *core/project*…

Flags: `--etag`, `--insight-type`, `--state-metadata`
