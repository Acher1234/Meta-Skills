# `gcloud compliance-manager frameworks`

Manage Framework resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a framework.

```bash
gcloud compliance-manager frameworks create FRAMEWORK
gcloud compliance-manager frameworks create my-framework-id --organization=my-organization-id --location=global --description="My framework description" --display-name="My framework display name" --controls='[{"name": "organizations/my-organization-id/locations/global/cloudControls/my-control-1", "majorRevisionId": "1", "parameters": []}]' \
gcloud compliance-manager frameworks create my-framework-id --project=my-project-number --location=global --description="My framework description" --display-name="My framework display name" --controls='[{"name": "projects/my-project-number/locations/global/cloudControls/my-control-1", "majorRevisionId": "1", "parameters": []}]' \
```

- `--location`: The location id of the framework resource. To set the `location` attribute: *…
- `--organization`: The organization id of the framework resource. To set the `organization`…
- `--description`: The description of the framework. The maximum length is 2000 characters.
- `--display-name`: The friendly name of the framework. The maximum length is 200 characters.

Flags: `--category`, `--cloud-control-details`

### `delete`  ⚠️ write

Delete a framework.

```bash
gcloud compliance-manager frameworks delete FRAMEWORK
gcloud compliance-manager frameworks delete my-framework-id --organization=my-organization-id --location=global
gcloud compliance-manager frameworks delete my-framework-id --project=my-project-number --location=global
```

- `--location`: The location id of the framework resource. To set the `location` attribute: *…
- `--organization`: The organization id of the framework resource. To set the `organization`…

### `describe`

Get a framework.

```bash
gcloud compliance-manager frameworks describe FRAMEWORK
gcloud compliance-manager frameworks describe my-framework-id --organization=my-organization-id --location=global
gcloud compliance-manager frameworks describe my-framework-id --project=my-project-number --location=global
```

- `--location`: The location id of the framework resource. To set the `location` attribute: *…
- `--organization`: The organization id of the framework resource. To set the `organization`…

Flags: `--major-revision-id`

### `list`

List frameworks.

```bash
gcloud compliance-manager frameworks list --location
gcloud compliance-manager frameworks list --organization=my-organization-id --location=global
gcloud compliance-manager frameworks list --project=my-project-number --location=global
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--organization`: The organization id of the location resource. To set the `organization`…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a framework.

```bash
gcloud compliance-manager frameworks update FRAMEWORK
gcloud compliance-manager frameworks update my-framework-id --organization=my-organization-id --location=global --description="New framework description"
gcloud compliance-manager frameworks update my-framework-id --project=my-project-number --location=global --description="New framework description"
```

- `--location`: The location id of the framework resource. To set the `location` attribute: *…
- `--organization`: The organization id of the framework resource. To set the `organization`…
- `--description`: The description of the framework. The maximum length is 2000 characters.

Flags: `--category`, `--cloud-control-details`, `--display-name` (+6 more: `--help`)
