# `gcloud certificate-manager maps`

Manage Certificate Manager certificate maps. Back to [index](index.md).

### `create`  ⚠️ write

Create a certificate map.

```bash
gcloud certificate-manager maps create MAP
```

- `--location`: The Cloud location for the certificate map. To set the `location` attribute: *…

Flags: `--async`, `--description`, `--labels`, `--tags`

### `delete`  ⚠️ write

Delete a certificate map.

```bash
gcloud certificate-manager maps delete MAP
```

- `--location`: The Cloud location for the certificate map. To set the `location` attribute: *…

Flags: `--async`

### `describe`

Describe an existing certificate map.

```bash
gcloud certificate-manager maps describe MAP
```

- `--location`: The Cloud location for the certificate map. To set the `location` attribute: *…

### `list`

List certificate maps.

```bash
gcloud certificate-manager maps list
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a certificate map.

```bash
gcloud certificate-manager maps update MAP
```

- `--location`: The Cloud location for the certificate map. To set the `location` attribute: *…

Flags: `--async`, `--description` (+3 more: `--help`)
