# `gcloud edge-cloud api-keys`

Read and manipulate API keys for Google Distributed Cloud. Back to [index](index.md).

### `create`  ⚠️ write

Create a Google Distributed Cloud API key.

```bash
gcloud edge-cloud api-keys create API_KEY --service-account --zone
gcloud edge-cloud api-keys create my-api-key --location=us-central1 --project=my-project \
```

- `--zone`: The Google Distributed Cloud zone ID where the API key will be created.
- `--service-account`: The ID of the service account to bind the API key to.
- `--location`: The location name. To set the `location` attribute: * provide the argument…

Flags: `--api-target`, `--async`, `--validity`

### `delete`  ⚠️ write

Delete a Google Distributed Cloud API key.

```bash
gcloud edge-cloud api-keys delete API_KEY
gcloud edge-cloud api-keys delete test-api-key --location=us-central1 --project=test-project
```

- `--location`: The location name. To set the `location` attribute: * provide the argument…

Flags: `--async`

### `describe`

Describe a Google Distributed Cloud API key.

```bash
gcloud edge-cloud api-keys describe API_KEY
gcloud edge-cloud api-keys describe test-api-key --location=us-central1 --project=test-project
```

- `--location`: The location name. To set the `location` attribute: * provide the argument…

### `list`

List Google Distributed Cloud API keys.

```bash
gcloud edge-cloud api-keys list --location
gcloud edge-cloud api-keys list --location=us-central1 --project=test-project
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
