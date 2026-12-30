# `gcloud apihub discovered-api-observations`

Manage Discovered Api Observation resources. Back to [index](index.md).

### `describe`

Describe a Discovered Api Observation.

```bash
gcloud apihub discovered-api-observations describe DISCOVERED_API_OBSERVATION
gcloud apihub discovered-api-observations describe my-observation --project=my-project --location=us-central1
```

- `--location`: The location id of the discoveredApiObservation resource. To set the…

### `list`

List Discovered Api Observations.

```bash
gcloud apihub discovered-api-observations list --location
gcloud apihub discovered-api-observations list --project=my-project --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
