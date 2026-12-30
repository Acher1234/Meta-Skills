# `gcloud edge-cloud service-accounts keys`

Google Distributed Cloud Service Account Keys gcloud commands. Back to [index](index.md).

### `create`  ⚠️ write

Create service account key for a service account on a Google Distributed Cloud zone.

```bash
gcloud edge-cloud service-accounts keys create OUTPUT_FILE --service-account
gcloud edge-cloud service-accounts keys create OUTPUT_FILE --service-account=sample-service-account --location=us-central1 --project=sample-project
```

- `--service-account`: ID of the Service Account or fully qualified identifier for the Service…
- `--location`: The location name. To set the `location` attribute: * provide the argument…

Flags: `--ca-cert-path`, `--validity`

### `describe`

Describe a service account key for a service account on a Google Distributed Cloud zone.

```bash
gcloud edge-cloud service-accounts keys describe KEY_ID --service-account
gcloud edge-cloud service-accounts keys describe KEY_ID --service-account=sample-service-account --location=us-central1 --project=sample-project
```

- `--service-account`: ID of the Service Account or fully qualified identifier for the Service…
- `--location`: The location name. To set the `location` attribute: * provide the argument…

### `disable`  ⚠️ write

Disable a service account key for a service account on a Google Distributed Cloud zone.

```bash
gcloud edge-cloud service-accounts keys disable KEY_ID --service-account
gcloud edge-cloud service-accounts keys disable KEY_ID --service-account=sample-service-account --location=us-central1 --project=sample-project
```

- `--service-account`: ID of the Service Account or fully qualified identifier for the Service…
- `--location`: The location name. To set the `location` attribute: * provide the argument…

### `list`

List service account keys for a service account on a Google Distributed Cloud zone.

```bash
gcloud edge-cloud service-accounts keys list --service-account
gcloud edge-cloud service-accounts keys list --service-account=sample-service-account --location=us-central1 --project=sample-project
```

- `--service-account`: ID of the Service Account or fully qualified identifier for the Service…
- `--location`: The location name. To set the `location` attribute: * provide the argument…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
