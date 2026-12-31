# `gcloud app domain-mappings`

View and manage your App Engine domain mappings. Back to [index](index.md).

### `create`  ⚠️ write

Creates a domain mapping.

```bash
gcloud app domain-mappings create DOMAIN
gcloud app domain-mappings create 'example.com'
gcloud app domain-mappings create '*.example.com' --certificate-management=manual --certificate-id=1234
```

- `--certificate-management`: Type of certificate management. 'automatic' will provision an SSL certificate…
- `--certificate-id`: A certificate id to use for this domain. May not be used on a domain mapping…

### `delete`  ⚠️ write

Deletes a specified domain mapping.

```bash
gcloud app domain-mappings delete DOMAIN
gcloud app domain-mappings delete '*.example.com'
```

### `describe`

Describes a specified domain mapping.

```bash
gcloud app domain-mappings describe DOMAIN
gcloud app domain-mappings describe '*.example.com'
```

### `list`

Lists domain mappings.

```bash
gcloud app domain-mappings list
gcloud app domain-mappings list
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Updates a domain mapping.

```bash
gcloud app domain-mappings update DOMAIN
gcloud app domain-mappings update '*.example.com' --certificate-id=1234
gcloud app domain-mappings update '*.example.com' --no-certificate-id
```

- `--certificate-id`: A certificate id to use for this domain. May not be used on a domain mapping…
- `--no-certificate-id`: Do not associate any certificate with this domain.

Flags: `--certificate-management`
