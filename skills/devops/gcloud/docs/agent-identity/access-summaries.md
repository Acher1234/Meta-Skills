# `gcloud agent-identity access-summaries`

Manage Access Summary resources. Back to [index](index.md).

### `describe`

Describe an access summary.

```bash
gcloud agent-identity access-summaries describe ACCESS_SUMMARY
gcloud agent-identity access-summaries describe my-summary --location=us-central1 --project=my-project
```

- `--location`: The location id of the accessSummary resource. To set the `location`…

Flags: `--endpoint-mode`

### `list`

List access summaries.

```bash
gcloud agent-identity access-summaries list --location
gcloud agent-identity access-summaries list --location=us-central1 --project=my-project
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--endpoint-mode`, `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
