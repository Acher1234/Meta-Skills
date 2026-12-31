# `gcloud apihub apis versions specs`

Manage Spec resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a Spec.

```bash
gcloud apihub apis versions specs create SPEC --display-name
gcloud apihub apis versions specs create --spec=my-spec --version=my-version --api=my-api --display-name="My Spec" --spec-type=openapi --project=my-project --location=us-central1
```

- `--display-name`: The display name of the spec. This can contain the file name of the spec.
- `--location`: For resources [spec, deployments], provides fallback value for resource…
- `--version`: The version id of the spec resource. To set the `version` attribute: * provide…
- `--api`: The api id of the spec resource. To set the `api` attribute: * provide the…

Flags: `--attributes`, `--contents`, `--contents-mime-type`, `--deployments`, `--documentation-external-uri`, `--lint-response-create-time`, `--lint-response-issues`, `--lint-response-linter`, `--lint-response-source`, `--lint-response-state`, `--lint-response-summary`, `--parsing-mode`, `--source-uri`, `--spec-type-enum-values`, `--spec-type-json-values`, `--spec-type-string-values`, `--spec-type-uri-values`

### `delete`  ⚠️ write

Delete a Spec.

```bash
gcloud apihub apis versions specs delete SPEC
gcloud apihub apis versions specs delete my-spec --version=my-version --api=my-api --project=my-project --location=us-central1
```

- `--location`: The location id of the spec resource. To set the `location` attribute: *…
- `--version`: The version id of the spec resource. To set the `version` attribute: * provide…
- `--api`: The api id of the spec resource. To set the `api` attribute: * provide the…

### `describe`

Describe a Spec.

```bash
gcloud apihub apis versions specs describe SPEC
gcloud apihub apis versions specs describe my-spec --version=my-version --api=my-api --project=my-project --location=us-central1
```

- `--location`: The location id of the spec resource. To set the `location` attribute: *…
- `--version`: The version id of the spec resource. To set the `version` attribute: * provide…
- `--api`: The api id of the spec resource. To set the `api` attribute: * provide the…

### `get-contents`

Get the contents of a spec.

```bash
gcloud apihub apis versions specs get-contents SPEC --api --location --version
gcloud apihub apis versions specs get-contents SPEC --api=API --version=VERSION --location=LOCATION
```

- `--location`: The location ID.
- `--api`: The API ID.
- `--version`: The version ID.

### `lint`

Lint a Spec.

```bash
gcloud apihub apis versions specs lint SPEC
gcloud apihub apis versions specs lint my-spec --version=my-version --api=my-api --project=my-project --location=us-central1
```

- `--location`: The location id of the spec resource. To set the `location` attribute: *…
- `--version`: The version id of the spec resource. To set the `version` attribute: * provide…
- `--api`: The api id of the spec resource. To set the `api` attribute: * provide the…

### `list`

List Specs.

```bash
gcloud apihub apis versions specs list --version
gcloud apihub apis versions specs list --version=my-version --api=my-api --project=my-project --location=us-central1
```

- `--version`: ID of the version or fully qualified identifier for the version. To set the…
- `--location`: The location id of the version resource. To set the `location` attribute: *…
- `--api`: The api id of the version resource. To set the `api` attribute: * provide the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update specs.

```bash
gcloud apihub apis versions specs update SPEC
gcloud apihub apis versions specs update my-spec --version=my-version --api=my-api --display-name="New Spec Name" --project=my-project --location=us-central1
```

- `--location`: For resources [spec, deployments], provides fallback value for resource…
- `--version`: The version id of the spec resource. To set the `version` attribute: * provide…
- `--api`: The api id of the spec resource. To set the `api` attribute: * provide the…
- `--display-name`: The display name of the spec. This can contain the file name of the spec.

Flags: `--attributes`, `--contents`, `--contents-mime-type`, `--deployments`, `--documentation-external-uri`, `--lint-response-create-time`, `--lint-response-issues`, `--lint-response-linter`, `--lint-response-source`, `--lint-response-state`, `--lint-response-summary`, `--parsing-mode`, `--source-uri`, `--spec-type-enum-values`, `--spec-type-json-values`, `--spec-type-string-values`, `--spec-type-uri-values` (+19 more: `--help`)
