# `gcloud compliance-manager cloud-controls`

Manage Cloud Control resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a cloud control.

```bash
gcloud compliance-manager cloud-controls create CLOUD_CONTROL
gcloud compliance-manager cloud-controls create my-cloud-control-id --organization=my-organization-id --location=global --display-name="My cloud control display name" --description="My cloud control description" --rules='[{"description":"VM IP forwarding check","ruleActionTypes":["rule-action-type-detective"],"celExpression":{"expression":"resource.canIpForward == false","resourceTypesValues":{"values":["compute.googleapis.com/Instance"]}}}]' \
gcloud compliance-manager cloud-controls create my-cloud-control-id --project=my-project-number --location=global --display-name="My cloud control display name" --description="My cloud control description" --rules='[{"description":"VM IP forwarding check","ruleActionTypes":["rule-action-type-detective"],"celExpression":{"expression":"resource.canIpForward == false","resourceTypesValues":{"values":["compute.googleapis.com/Instance"]}}}]' \
```

- `--location`: The location id of the cloudControl resource. To set the `location` attribute:…
- `--organization`: The organization id of the cloudControl resource. To set the `organization`…
- `--display-name`: The friendly name of the cloud control. The maximum length is 200 characters.
- `--description`: A description of the cloud control. The maximum length is 2000 characters.
- `--rules`: The rules that you can enforce to meet your security or compliance intent.…

Flags: `--categories`, `--finding-category`, `--parameter-spec`, `--remediation-steps`, `--severity`, `--supported-cloud-providers`, `--supported-target-resource-types`

### `delete`  ⚠️ write

Delete a cloud control.

```bash
gcloud compliance-manager cloud-controls delete CLOUD_CONTROL
gcloud compliance-manager cloud-controls delete my-cloud-control-id --organization=my-organization-id --location=global
gcloud compliance-manager cloud-controls delete my-cloud-control-id --project=my-project-number --location=global
```

- `--location`: The location id of the cloudControl resource. To set the `location` attribute:…
- `--organization`: The organization id of the cloudControl resource. To set the `organization`…

### `describe`

Get a cloud control.

```bash
gcloud compliance-manager cloud-controls describe CLOUD_CONTROL
gcloud compliance-manager cloud-controls describe my-cloud-control-id --organization=my-organization-id --location=global
gcloud compliance-manager cloud-controls describe my-cloud-control-id --project=my-project-number --location=global
```

- `--location`: The location id of the cloudControl resource. To set the `location` attribute:…
- `--organization`: The organization id of the cloudControl resource. To set the `organization`…

Flags: `--major-revision-id`

### `list`

List cloud controls.

```bash
gcloud compliance-manager cloud-controls list --location
gcloud compliance-manager cloud-controls list --organization=my-organization-id --location=global
gcloud compliance-manager cloud-controls list --project=my-project-number --location=global
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--organization`: The organization id of the location resource. To set the `organization`…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
