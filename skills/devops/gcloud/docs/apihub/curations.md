# `gcloud apihub curations`

Manage Curation resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a Curation.

```bash
gcloud apihub curations create CURATION --display-name
gcloud apihub curations create --curation=my-curation --display-name="My Curation" --project=my-project --location=us-central1
```

- `--display-name`: The display name of the curation.
- `--location`: The location id of the curation resource. To set the `location` attribute: *…

Flags: `--application-integration-endpoint-details-trigger-id`, `--application-integration-endpoint-details-uri`, `--description`

### `delete`  ⚠️ write

Delete a Curation.

```bash
gcloud apihub curations delete CURATION
gcloud apihub curations delete my-curation --project=my-project --location=us-central1
```

- `--location`: The location id of the curation resource. To set the `location` attribute: *…

### `describe`

Describe a Curation.

```bash
gcloud apihub curations describe CURATION
gcloud apihub curations describe my-curation --project=my-project --location=us-central1
```

- `--location`: The location id of the curation resource. To set the `location` attribute: *…

### `list`

List Curations.

```bash
gcloud apihub curations list --location
gcloud apihub curations list --project=my-project --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a Curation.

```bash
gcloud apihub curations update CURATION
gcloud apihub curations update my-curation --display-name="New Curation Name" --project=my-project --location=us-central1
```

- `--location`: The location id of the curation resource. To set the `location` attribute: *…
- `--display-name`: The display name of the curation.

Flags: `--application-integration-endpoint-details-trigger-id`, `--application-integration-endpoint-details-uri`, `--description` (+1 more: `--help`)
