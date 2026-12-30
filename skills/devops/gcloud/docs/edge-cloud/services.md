# `gcloud edge-cloud services`

GDC Connected Service gcloud commands. Back to [index](index.md).

### `describe`

Describe a Google Cloud Platform service enabled on a Google Distributed Cloud zone.

```bash
gcloud edge-cloud services describe ZONAL_SERVICE
gcloud edge-cloud services describe service-id --location=us-central1 --project=sample-project
```

- `--location`: The location name. To set the `location` attribute: * provide the argument…

### `enable`  ⚠️ write

Enables a Google Cloud Platform service on a Google Distributed Cloud zone.

```bash
gcloud edge-cloud services enable SERVICE_NAME --location --zone
gcloud edge-cloud services enable sample-service --location=us-central1 --project=sample-project --zone=sample-zone
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--zone`: Google Distributed Cloud zone.

Flags: `--async`, `--id`

### `list`

List Google Cloud Platform services enabled on a Google Distributed Cloud zone.

```bash
gcloud edge-cloud services list --location
gcloud edge-cloud services list --location=us-central1 --project=sample-project
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
