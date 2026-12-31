# `gcloud apphub discovered-workloads`

Manage App Hub Discovered Workloads. Back to [index](index.md).

### `describe`

Describe an Apphub discovered workload.

```bash
gcloud apphub discovered-workloads describe DISCOVERED_WORKLOAD
gcloud apphub discovered-workloads describe my-discovered-workload --location=us-east1
```

- `--location`: The Cloud location for the discoveredWorkload. To set the `location`…

### `list`

List Apphub discovered workloads that could be added to an application.

```bash
gcloud apphub discovered-workloads list --location
gcloud apphub discovered-workloads list --location=us-east1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `lookup`

Lookup an Apphub discovered workload with URI.

```bash
gcloud apphub discovered-workloads lookup --location --uri
gcloud apphub discovered-workloads lookup --location=us-east1 --uri=my-workload-uri
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--uri`: Google Cloud Platform resource URI to look up workload for.
