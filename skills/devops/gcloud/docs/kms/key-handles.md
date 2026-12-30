# `gcloud kms key-handles`

Create and manage KeyHandle resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a new KeyHandle.

```bash
gcloud kms key-handles create (--generate-key-handle-id \| --key-handle-id) --location --resource-type
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--generate-key-handle-id`: Generate a KeyHandle id for the new KeyHandle resource.
- `--key-handle-id`: The KeyHandle id for the new KeyHandle resource.
- `--resource-type`: The resource type selector for KeyHandle resources of the form…

### `describe`

Get metadata for a KeyHandle.

```bash
gcloud kms key-handles describe KEY_HANDLE
gcloud kms key-handles describe my-key-handle --location=us-central1
```

- `--location`: The location of the resource. To set the `location` attribute: * provide the…

### `list`

List KeyHandle resources within a project and location.

```bash
gcloud kms key-handles list --location --resource-type
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--resource-type`: The resource type selector for KeyHandle resources of the form…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
