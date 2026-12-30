# `gcloud apihub apis versions`

Manage Version resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a Version.

```bash
gcloud apihub apis versions create VERSION --display-name
gcloud apihub apis versions create --version=my-version --api=my-api --display-name="My Version" --project=my-project --location=us-central1
```

- `--display-name`: The display name of the version.
- `--location`: For resources [version, deployments, selected-deployment], provides fallback…
- `--api`: The api id of the version resource. To set the `api` attribute: * provide the…

Flags: `--accreditation-enum-values`, `--accreditation-json-values`, `--accreditation-string-values`, `--accreditation-uri-values`, `--attributes`, `--compliance-enum-values`, `--compliance-json-values`, `--compliance-string-values`, `--compliance-uri-values`, `--deployments`, `--description`, `--documentation-external-uri`, `--lifecycle-enum-values`, `--lifecycle-json-values`, `--lifecycle-string-values`, `--lifecycle-uri-values`, `--selected-deployment`

### `delete`  ⚠️ write

Delete a Version.

```bash
gcloud apihub apis versions delete VERSION
gcloud apihub apis versions delete my-version --api=my-api --project=my-project --location=us-central1
```

- `--location`: The location id of the version resource. To set the `location` attribute: *…
- `--api`: The api id of the version resource. To set the `api` attribute: * provide the…

Flags: `--force`

### `describe`

Describe a Version.

```bash
gcloud apihub apis versions describe VERSION
gcloud apihub apis versions describe my-version --api=my-api --project=my-project --location=us-central1
```

- `--location`: The location id of the version resource. To set the `location` attribute: *…
- `--api`: The api id of the version resource. To set the `api` attribute: * provide the…

### `list`

List Versions.

```bash
gcloud apihub apis versions list --api
gcloud apihub apis versions list --api=my-api --project=my-project --location=us-central1
```

- `--api`: ID of the api or fully qualified identifier for the api. To set the `api`…
- `--location`: The location id of the api resource. To set the `location` attribute: *…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update versions.

```bash
gcloud apihub apis versions update VERSION
gcloud apihub apis versions update my-version --api=my-api --display-name="New Display Name" --project=my-project --location=us-central1
```

- `--location`: For resources [version, deployments, selected-deployment], provides fallback…
- `--api`: The api id of the version resource. To set the `api` attribute: * provide the…
- `--display-name`: The display name of the version.

Flags: `--accreditation-enum-values`, `--accreditation-json-values`, `--accreditation-string-values`, `--accreditation-uri-values`, `--attributes`, `--compliance-enum-values`, `--compliance-json-values`, `--compliance-string-values`, `--compliance-uri-values`, `--deployments`, `--description`, `--documentation-external-uri`, `--lifecycle-enum-values`, `--lifecycle-json-values`, `--lifecycle-string-values`, `--lifecycle-uri-values`, `--selected-deployment` (+20 more: `--help`)
