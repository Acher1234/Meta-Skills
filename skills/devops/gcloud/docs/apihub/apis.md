# `gcloud apihub apis`

Manage Api resources. Back to [index](index.md).

### `create`  ⚠️ write

Create apis.

```bash
gcloud apihub apis create --display-name
gcloud apihub apis create --api=my-api --display-name="My API" --project=my-project --location=us-central1
```

- `--display-name`: The display name of the API resource.
- `--location`: For resources [api, selected-version], provides fallback value for resource…
- `--api`: For resources [api, selected-version], provides fallback value for resource…

Flags: `--api-functional-requirements-enum-values`, `--api-functional-requirements-json-values`, `--api-functional-requirements-string-values`, `--api-functional-requirements-uri-values`, `--api-requirements-enum-values`, `--api-requirements-json-values`, `--api-requirements-string-values`, `--api-requirements-uri-values`, `--api-style-enum-values`, `--api-style-json-values`, `--api-style-string-values`, `--api-style-uri-values`, `--api-technical-requirements-enum-values`, `--api-technical-requirements-json-values`, `--api-technical-requirements-string-values`, `--api-technical-requirements-uri-values`, `--attributes`, `--business-unit-enum-values`, `--business-unit-json-values`, `--business-unit-string-values` (+19 more: `--help`)

### `delete`  ⚠️ write

Delete an Api.

```bash
gcloud apihub apis delete API
gcloud apihub apis delete my-api --project=my-project --location=us-central1
```

- `--location`: The location id of the api resource. To set the `location` attribute: *…

Flags: `--force`

### `describe`

Describe an Api.

```bash
gcloud apihub apis describe API
gcloud apihub apis describe my-api --project=my-project --location=us-central1
```

- `--location`: The location id of the api resource. To set the `location` attribute: *…

### `list`

List Apis.

```bash
gcloud apihub apis list --location
gcloud apihub apis list --project=my-project --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update apis.

```bash
gcloud apihub apis update
gcloud apihub apis update --api=my-api --project=my-project --location=us-central1
```

- `--location`: For resources [api, selected-version], provides fallback value for resource…
- `--api`: For resources [api, selected-version], provides fallback value for resource…

Flags: `--api-functional-requirements-enum-values`, `--api-functional-requirements-json-values`, `--api-functional-requirements-string-values`, `--api-functional-requirements-uri-values`, `--api-requirements-enum-values`, `--api-requirements-json-values`, `--api-requirements-string-values`, `--api-requirements-uri-values`, `--api-style-enum-values`, `--api-style-json-values`, `--api-style-string-values`, `--api-style-uri-values`, `--api-technical-requirements-enum-values`, `--api-technical-requirements-json-values`, `--api-technical-requirements-string-values`, `--api-technical-requirements-uri-values`, `--attributes`, `--business-unit-enum-values`, `--business-unit-json-values`, `--business-unit-string-values` (+63 more: `--help`)
