# `gcloud edge-cloud projects`

Google Distributed Cloud Connected Project gcloud commands. Back to [index](index.md).

### `describe`

Describe a Google Cloud Platform project enabled on Google Distributed Cloud zone.

```bash
gcloud edge-cloud projects describe ZONAL_PROJECT
gcloud edge-cloud projects describe sample-project --location=us-central1 --zone=sample-zone --organization=sample-org
```

- `--location`: The location name. To set the `location` attribute: * provide the argument…
- `--zone`: The name of the Google Distributed Cloud Edge zone. To set the `zone`…
- `--organization`: The organization name. To set the `organization` attribute: * provide the…

### `enable`  ⚠️ write

Enables a Google Cloud Platform project on Google Distributed Cloud zone.

```bash
gcloud edge-cloud projects enable ZONAL_PROJECT
gcloud edge-cloud projects enable sample-project --location=us-central1 --zone=sample-zone --organization=sample-org
```

- `--location`: For resources [location, zonal_project, zone], provides fallback value for…
- `--zone`: For resources [zonal_project, zone], provides fallback value for resource zone…
- `--organization`: For resources [location, organization, zonal_project, zone], provides fallback…

Flags: `--async`

### `list`

List the Google Cloud Platform projects enabled on Google Distributed Cloud zone.

```bash
gcloud edge-cloud projects list --zone
gcloud edge-cloud projects list --location=us-central1 --zone=sample-zone --organization=sample-org
```

- `--zone`: ID of the zone or fully qualified identifier for the zone. To set the `zone`…
- `--location`: The location name. To set the `location` attribute: * provide the argument…
- `--organization`: The organization name. To set the `organization` attribute: * provide the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
