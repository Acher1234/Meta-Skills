# `gcloud parametermanager parameters`

Manage Parameter Manager parameter resources. Back to [index](index.md).

### `create`  ⚠️ write

Creates a Parameter Manager parameter.

```bash
gcloud parametermanager parameters create PARAMETER
gcloud parametermanager parameters create my-parameter --location=global
```

- `--location`: For resources [parameter, kms-key], provides fallback value for resource…

Flags: `--key-ring`, `--kms-key`, `--labels`, `--parameter-format`, `--request-id`

### `delete`  ⚠️ write

Deletes a single Parameter Manager parameter resource.

```bash
gcloud parametermanager parameters delete PARAMETER
gcloud parametermanager parameters delete my-parameter --location=global
```

- `--location`: The location id of the parameter resource. To set the `location` attribute: *…

Flags: `--request-id`

### `describe`

Gets a single Parameter Manager parameter.

```bash
gcloud parametermanager parameters describe PARAMETER
gcloud parametermanager parameters describe my-parameter --location=global
```

- `--location`: The location id of the parameter resource. To set the `location` attribute: *…

### `list`

Lists Parameter Manager parameters.

```bash
gcloud parametermanager parameters list --location
gcloud parametermanager parameters list --location=global
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Updates the metadata of an Parameter Manager parameter resource.

```bash
gcloud parametermanager parameters update PARAMETER
gcloud parametermanager parameters update my-parameter --location=global
```

- `--location`: For resources [parameter, kms-key], provides fallback value for resource…

Flags: `--key-ring`, `--kms-key`, `--labels`, `--parameter-format`, `--request-id` (+4 more: `--help`)
