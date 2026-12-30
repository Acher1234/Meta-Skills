# `gcloud apihub dependencies`

Manage Dependency resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a Dependency.

```bash
gcloud apihub dependencies create DEPENDENCY
gcloud apihub dependencies create --dependency=my-dependency --consumer=projects/my-project/locations/us-central1/apis/my-api/versions/v1/operations/get-users --supplier=projects/my-project/locations/us-central1/apis/other-api/versions/v1/operations/list-items --project=my-project --location=us-central1
```

- `--location`: The location id of the dependency resource. To set the `location` attribute: *…

Flags: `--attributes`, `--consumer-external-api-resource-name`, `--consumer-operation-resource-name`, `--description`, `--supplier-external-api-resource-name`, `--supplier-operation-resource-name`

### `delete`  ⚠️ write

Delete a Dependency.

```bash
gcloud apihub dependencies delete DEPENDENCY
gcloud apihub dependencies delete my-dependency --project=my-project --location=us-central1
```

- `--location`: The location id of the dependency resource. To set the `location` attribute: *…

### `describe`

Describe a Dependency.

```bash
gcloud apihub dependencies describe DEPENDENCY
gcloud apihub dependencies describe my-dependency --project=my-project --location=us-central1
```

- `--location`: The location id of the dependency resource. To set the `location` attribute: *…

### `list`

List Dependencies.

```bash
gcloud apihub dependencies list --location
gcloud apihub dependencies list --project=my-project --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a Dependency.

```bash
gcloud apihub dependencies update DEPENDENCY
gcloud apihub dependencies update my-dependency --description="New Description" --project=my-project --location=us-central1
```

- `--location`: The location id of the dependency resource. To set the `location` attribute: *…
- `--description`: Human readable description corresponding of the dependency.

Flags: `--attributes` (+3 more: `--help`)
