# `gcloud secrets versions`

Manage secret versions. Back to [index](index.md).

### `access`

Access a secret version's data.

```bash
gcloud secrets versions access VERSION
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--out-file`, `--secret`

### `add`  ⚠️ write

Create a new version of an existing secret.

```bash
gcloud secrets versions add SECRET --data-file
```

- `--data-file`: File path from which to read secret data. Set this to "-" to read the secret…
- `--location`: ID of the location or fully qualified identifier for the location. To set the…

### `describe`

Describe metadata about the secret version.

```bash
gcloud secrets versions describe VERSION
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--secret`

### `destroy`  ⚠️ write

Destroy a secret version's metadata and secret data.

```bash
gcloud secrets versions destroy VERSION
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--etag`, `--secret`

### `disable`  ⚠️ write

Disable the version of the provided secret.

```bash
gcloud secrets versions disable VERSION
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--etag`, `--secret`

### `enable`  ⚠️ write

Enable the version of the provided secret.

```bash
gcloud secrets versions enable VERSION
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--etag`, `--secret`

### `list`

List all versions for a secret.

```bash
gcloud secrets versions list SECRET
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
