# `gcloud apihub api-hub-instances`

Manage Api Hub Instance resources. Back to [index](index.md).

### `create`  ⚠️ write

Create an Api Hub Instance.

```bash
gcloud apihub api-hub-instances create API_HUB_INSTANCE
gcloud apihub api-hub-instances create --project=my-project --location=us-central1
```

- `--location`: The location id of the apiHubInstance resource. To set the `location`…

Flags: `--async`, `--config-cmek-key-name`, `--config-disable-search`, `--config-encryption-type`, `--config-vertex-location`, `--description`, `--labels`

### `delete`  ⚠️ write

Delete an Api Hub Instance.

```bash
gcloud apihub api-hub-instances delete API_HUB_INSTANCE
gcloud apihub api-hub-instances delete --project=my-project --location=us-central1
```

- `--location`: The location id of the apiHubInstance resource. To set the `location`…

Flags: `--async`

### `describe`

Describe an Api Hub Instance.

```bash
gcloud apihub api-hub-instances describe API_HUB_INSTANCE
gcloud apihub api-hub-instances describe --project=my-project --location=us-central1
```

- `--location`: The location id of the apiHubInstance resource. To set the `location`…

### `lookup`

lookup apiHubInstances.

```bash
gcloud apihub api-hub-instances lookup --location
gcloud apihub api-hub-instances lookup
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
