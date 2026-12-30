# `gcloud app ssl-certificates`

View and manage your App Engine SSL certificates. Back to [index](index.md).

### `create`  ⚠️ write

Uploads a new SSL certificate.

```bash
gcloud app ssl-certificates create --certificate --display-name --private-key
gcloud app ssl-certificates create --display-name='example cert'                   --certificate='/home/user/me/my_cert.cer'                   --private-key='/home/user/me/my_key.pfx'
```

- `--display-name`: A display name for this certificate.
- `--certificate`: The file path for the new certificate to upload. Must be in PEM x.509 format…
- `--private-key`: The file path to a local RSA private key file. The private key must be PEM…

### `delete`  ⚠️ write

Deletes an SSL certificate.

```bash
gcloud app ssl-certificates delete ID
gcloud app ssl-certificates delete 1234
```

### `describe`

Describes a specified SSL certificate.

```bash
gcloud app ssl-certificates describe ID
gcloud app ssl-certificates describe 1234
```

### `list`

Lists the SSL certificates.

```bash
gcloud app ssl-certificates list
gcloud app ssl-certificates list
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Updates an SSL certificate.

```bash
gcloud app ssl-certificates update ID
gcloud app ssl-certificates update 1234 --display-name='updated name'                 --certificate='/home/user/me/new_cert.cer'                 --private-key='/home/user/me/new_key.pfx'
```

- `--display-name`: A display name for this certificate.
- `--certificate`: The file path for the new certificate to upload. Must be in PEM x.509 format…
- `--private-key`: The file path to a local RSA private key file. The private key must be PEM…
