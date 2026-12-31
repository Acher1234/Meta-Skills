# `gcloud edge-cloud service-accounts`

Google Distributed Cloud Service Account gcloud commands. Back to [index](index.md).

### `create`  ⚠️ write

Creates a Service Account on a Google Distributed Cloud zone.

```bash
gcloud edge-cloud service-accounts create SERVICE_ACCOUNT --zone
gcloud edge-cloud service-accounts create sample-service-account --location=us-central1 --project=sample-project --zone=sample-zone
```

- `--zone`: Google Distributed Cloud zone name.
- `--location`: The location name. To set the `location` attribute: * provide the argument…

Flags: `--async`

### `delete`  ⚠️ write

Deletes a Service Account on a Google Distributed Cloud zone.

```bash
gcloud edge-cloud service-accounts delete SERVICE_ACCOUNT
gcloud edge-cloud service-accounts delete sample-service-account --location=us-central1 --project=sample-project
```

- `--location`: The location name. To set the `location` attribute: * provide the argument…

Flags: `--async`

### `describe`

Describes a Service Account on a Google Distributed Cloud zone.

```bash
gcloud edge-cloud service-accounts describe SERVICE_ACCOUNT
gcloud edge-cloud service-accounts describe sample-service-account --location=us-central1 --project=sample-project
```

- `--location`: The location name. To set the `location` attribute: * provide the argument…

### `list`

List Service Accounts in a given project and location on a Google Distributed Cloud zone.

```bash
gcloud edge-cloud service-accounts list --location
gcloud edge-cloud service-accounts list --location=us-central1 --project=sample-project
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
