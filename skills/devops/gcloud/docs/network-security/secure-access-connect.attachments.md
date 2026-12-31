# `gcloud network-security secure-access-connect attachments`

Manage Secure Access Connect attachments. Back to [index](index.md).

### `create`  ⚠️ write

Create a SAC attachment.

```bash
gcloud network-security secure-access-connect attachments create SAC_ATTACHMENT --gateway --realm
gcloud network-security secure-access-connect attachments create my-attachment --location=us-central1 --realm=my-realm --gateway=my-gateway
```

- `--realm`: SAC realm to which this attachment belongs.
- `--gateway`: NCC gateway whose traffic will be inspected by this attachment.
- `--location`: The location Id. To set the `location` attribute: * provide the argument…

Flags: `--async`

### `delete`  ⚠️ write

Delete a SAC attachment.

```bash
gcloud network-security secure-access-connect attachments delete SAC_ATTACHMENT
gcloud network-security secure-access-connect attachments delete my-attachment --location=us-central1
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

Flags: `--async`

### `describe`

Describe a SAC attachment.

```bash
gcloud network-security secure-access-connect attachments describe SAC_ATTACHMENT
gcloud network-security secure-access-connect attachments describe my-attachment --location=us-central1
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

### `list`

List SAC attachments.

```bash
gcloud network-security secure-access-connect attachments list --location
gcloud network-security secure-access-connect attachments list --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`
