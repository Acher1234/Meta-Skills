# `gcloud design-center spaces`

Manage space resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a space.

```bash
gcloud design-center spaces create SPACE
gcloud design-center spaces create my-space --project=my-project --location=us-central1
gcloud design-center spaces create projects/my-project/locations/us-central1/spaces/my-space
```

- `--location`: The location id of the space resource. To set the `location` attribute: *…

Flags: `--description`, `--display-name`, `--enable-gcp-shared-templates`, `--gcs-bucket`, `--tags`

### `delete`  ⚠️ write

Delete a space.

```bash
gcloud design-center spaces delete SPACE
gcloud design-center spaces delete my-space --project=my-project --location=us-central1
gcloud design-center spaces delete projects/my-project/locations/us-central1/spaces/my-space
```

- `--location`: The location id of the space resource. To set the `location` attribute: *…

Flags: `--force`

### `describe`

Describe a space.

```bash
gcloud design-center spaces describe SPACE
gcloud design-center spaces describe my-space --project=my-project --location=us-central1
gcloud design-center spaces describe projects/my-project/locations/us-central1/spaces/my-space
```

- `--location`: The location id of the space resource. To set the `location` attribute: *…

### `get-iam-policy`

Get the IAM policy for a Design Center space.

```bash
gcloud design-center spaces get-iam-policy SPACE
gcloud design-center spaces get-iam-policy my-space --location=us-central1 --project=my-project
```

- `--location`: The Cloud location for the space. To set the `location` attribute: * provide…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List spaces.

```bash
gcloud design-center spaces list --location
gcloud design-center spaces list --project=my-project --location=us-central1
gcloud design-center spaces list --location=projects/my-project/locations/us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a Design Center space as defined in a JSON/YAML file.

```bash
gcloud design-center spaces set-iam-policy SPACE POLICY_FILE
gcloud design-center spaces set-iam-policy my-space --location=us-central1 --project=my-project /path/to/my_policy.json
gcloud design-center spaces set-iam-policy my-space --location=us-central1 --project=my-project /path/to/my_policy.yaml
```

- `--location`: The Cloud location for the space. To set the `location` attribute: * provide…

### `test-iam-permissions`

Test IAM permissions for a Design Center space.

```bash
gcloud design-center spaces test-iam-permissions SPACE --permissions
gcloud design-center spaces test-iam-permissions my-space --location=us-central1 --project=my-project               --permissions=designcenter.spaces.get,designcenter.spaces.update
```

- `--permissions`: The set of permissions to check for the resource.
- `--location`: The Cloud location for the space. To set the `location` attribute: * provide…

### `update`  ⚠️ write

Update a space.

```bash
gcloud design-center spaces update SPACE
gcloud design-center spaces update my-space --project=my-project --location=us-central1 --display-name="My New Space Name"
gcloud design-center spaces update projects/my-project/locations/us-central1/spaces/my-space --display-name="My New Space Name"
```

- `--location`: The location id of the space resource. To set the `location` attribute: *…
- `--display-name`: Display name for the space.

Flags: `--description`, `--enable-gcp-shared-templates`, `--gcs-bucket`
