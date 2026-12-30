# `gcloud service-extensions authz-extensions`

Manage Service Extensions `AuthzExtension` resources. Back to [index](index.md).

### `delete`  ⚠️ write

Delete an `AuthzExtension` resource.

```bash
gcloud service-extensions authz-extensions delete AUTHZ_EXTENSION
gcloud service-extensions authz-extensions delete my-authz-extension --location=us-central1
```

- `--location`: Cloud region in which the resource is located. To set the `location`…

Flags: `--async`

### `describe`

Describe an `AuthzExtension` resource.

```bash
gcloud service-extensions authz-extensions describe AUTHZ_EXTENSION
gcloud service-extensions authz-extensions describe my-authz-extension --location=us-central1
```

- `--location`: Cloud region in which the resource is located. To set the `location`…

### `import`  ⚠️ write

Import an `AuthzExtension` resource.

```bash
gcloud service-extensions authz-extensions import AUTHZ_EXTENSION
gcloud service-extensions authz-extensions import my-authz-extension --source=my-authz-extension.yaml --location=us-central1
```

- `--location`: Cloud region in which the resource is located. To set the `location`…
- `--source`: Path to a YAML file containing the configuration export data. The YAML file…

Flags: `--async`

### `list`

List `AuthzExtension` resources.

```bash
gcloud service-extensions authz-extensions list --location
gcloud service-extensions authz-extensions list --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
