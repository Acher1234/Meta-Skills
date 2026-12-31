# `gcloud apihub external-apis`

Manage External Api resources. Back to [index](index.md).

### `create`  ⚠️ write

Create an External Api.

```bash
gcloud apihub external-apis create EXTERNAL_API --display-name
gcloud apihub external-apis create --external-api=my-external-api --display-name="My External API" --project=my-project --location=us-central1
```

- `--display-name`: Display name of the external API. Max length is 63 characters (Unicode Code…
- `--location`: The location id of the externalApi resource. To set the `location` attribute:…

Flags: `--attributes`, `--description`, `--documentation-external-uri`, `--endpoints`, `--paths`

### `delete`  ⚠️ write

Delete an External Api.

```bash
gcloud apihub external-apis delete EXTERNAL_API
gcloud apihub external-apis delete my-external-api --project=my-project --location=us-central1
```

- `--location`: The location id of the externalApi resource. To set the `location` attribute:…

### `describe`

Describe an External Api.

```bash
gcloud apihub external-apis describe EXTERNAL_API
gcloud apihub external-apis describe my-external-api --project=my-project --location=us-central1
```

- `--location`: The location id of the externalApi resource. To set the `location` attribute:…

### `list`

List External Apis.

```bash
gcloud apihub external-apis list --location
gcloud apihub external-apis list --project=my-project --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update an External Api.

```bash
gcloud apihub external-apis update EXTERNAL_API
gcloud apihub external-apis update my-external-api --display-name="New External API Name" --project=my-project --location=us-central1
```

- `--location`: The location id of the externalApi resource. To set the `location` attribute:…
- `--display-name`: Display name of the external API. Max length is 63 characters (Unicode Code…

Flags: `--attributes`, `--description`, `--documentation-external-uri`, `--endpoints`, `--paths` (+10 more: `--help`)
