# `gcloud eventarc google-api-sources`

Manage Eventarc Google API sources. Back to [index](index.md).

### `create`  ⚠️ write

Create an Eventarc Google API source.

```bash
gcloud eventarc google-api-sources create GOOGLE_API_SOURCE --destination-message-bus
gcloud eventarc google-api-sources create my-google-api-source --location=us-central1 --destination-message-bus=my-message-bus
```

- `--destination-message-bus`: ID of the message bus or fully qualified identifier for the message bus. To…
- `--location`: The location for the Eventarc Google API source, which should be one of the…

Flags: `--async`, `--crypto-key`, `--destination-message-bus-project`, `--labels`, `--logging-config`, `--organization-subscription`, `--project-subscriptions`

### `delete`  ⚠️ write

Delete an Eventarc Google API source.

```bash
gcloud eventarc google-api-sources delete GOOGLE_API_SOURCE
gcloud eventarc google-api-sources delete my-google-api-source --location=us-central1
```

- `--location`: The location for the Eventarc Google API source, which should be one of the…

Flags: `--async`

### `describe`

Describe an Eventarc Google API source.

```bash
gcloud eventarc google-api-sources describe GOOGLE_API_SOURCE
gcloud eventarc google-api-sources describe my-google-api-source --location=us-central1
```

- `--location`: The location for the Eventarc Google API source, which should be one of the…

### `list`

List Eventarc Google API sources.

```bash
gcloud eventarc google-api-sources list
gcloud eventarc google-api-sources list --location=us-central1
gcloud eventarc google-api-sources list --location=-
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update an Eventarc Google API source.

```bash
gcloud eventarc google-api-sources update GOOGLE_API_SOURCE
gcloud eventarc google-api-sources update my-google-api-source --location=us-central1 --destination-message-bus=my-message-bus
gcloud eventarc google-api-sources update my-google-api-source --location=us-central1 --logging-config=INFO
```

- `--location`: The location for the Eventarc Google API source, which should be one of the…
- `--destination-message-bus`: ID of the message bus or fully qualified identifier for the message bus. To…
- `--logging-config`: The logging config of the Google API source. _LOGGING_CONFIG_ must be one of:…

Flags: `--async`, `--crypto-key`, `--destination-message-bus-project`, `--organization-subscription`, `--project-subscriptions` (+5 more: `--help`)
