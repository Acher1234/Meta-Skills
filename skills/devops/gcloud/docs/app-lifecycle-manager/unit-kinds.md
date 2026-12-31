# `gcloud app-lifecycle-manager unit-kinds`

Manage App Lifecycle Manager unit kinds. Back to [index](index.md).

### `create`  ⚠️ write

Create a unit kind.

```bash
gcloud app-lifecycle-manager unit-kinds create UNIT_KIND --saas
gcloud app-lifecycle-manager unit-kinds create my-unit-kind --location=us-central1 --saas=my-saas
gcloud app-lifecycle-manager unit-kinds create my-unit-kind --location=us-central1 --saas=my-saas --labels=env=prod
```

- `--saas`: ID of the saas or fully qualified identifier for the saas. To set the `saas`…
- `--location`: For resources [default-release, saas, unit_kind], provides fallback value for…
- `--labels`: Labels on the resource, which can be used for categorization, similar to…

Flags: `--app-params-group`, `--application-template-component`, `--application-template-component-revision`, `--composite-ref-application-template`, `--composite-ref-revision`, `--default-release`, `--dependencies`, `--input-variable-mappings`, `--output-variable-mappings`, `--scope-type`

### `delete`  ⚠️ write

Delete a unit kind.

```bash
gcloud app-lifecycle-manager unit-kinds delete UNIT_KIND
gcloud app-lifecycle-manager unit-kinds delete my-unit-kind --location=us-central1
gcloud app-lifecycle-manager unit-kinds delete my-unit-kind --location=us-central1 --quiet
```

- `--location`: Location ID To set the `location` attribute: * provide the argument…

### `describe`

Describe a unit kind.

```bash
gcloud app-lifecycle-manager unit-kinds describe UNIT_KIND
gcloud app-lifecycle-manager unit-kinds describe my-unit-kind --location=us-central1
gcloud app-lifecycle-manager unit-kinds describe my-unit-kind --location=us-central1 --format="yaml(saas,defaultRelease)"
```

- `--location`: Location ID To set the `location` attribute: * provide the argument…

### `list`

List unit kinds.

```bash
gcloud app-lifecycle-manager unit-kinds list
gcloud app-lifecycle-manager unit-kinds list --location=us-central1
gcloud app-lifecycle-manager unit-kinds list --filter="labels.env=prod" --format="value(name)"
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--filter`: Apply a Boolean filter _EXPRESSION_ to each resource item to be listed. If the…

Flags: `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a unit kind.

```bash
gcloud app-lifecycle-manager unit-kinds update UNIT_KIND
gcloud app-lifecycle-manager unit-kinds update my-unit-kind --location=us-central1 --default-release=my-release
gcloud app-lifecycle-manager unit-kinds update my-unit-kind --location=us-central1 --update-labels=env=prod --clear-default-release
```

- `--location`: For resources [default-release, saas, unit_kind], provides fallback value for…
- `--default-release`: ID of the release or fully qualified identifier for the release. To set the…
- `--update-labels`: Update labels value or add key value pair. Labels on the resource, which can…
- `--clear-default-release`: Clear default_release value and set to null.

Flags: `--app-params-group`, `--application-template-component`, `--application-template-component-revision`, `--composite-ref-application-template`, `--composite-ref-revision`, `--dependencies`, `--input-variable-mappings`, `--labels`, `--output-variable-mappings`, `--saas`, `--scope-type` (+13 more: `--help`)
