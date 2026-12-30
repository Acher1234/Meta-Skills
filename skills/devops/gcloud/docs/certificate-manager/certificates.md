# `gcloud certificate-manager certificates`

Manage Certificate Manager certificates. Back to [index](index.md).

### `create`  ⚠️ write

Create a certificate.

```bash
gcloud certificate-manager certificates create CERTIFICATE
gcloud certificate-manager certificates create www-example-com --private-key-file=key.pem --certificate-file=cert.pem
gcloud certificate-manager certificates create api-example-com --domains="api.example.com"
```

- `--location`: The Cloud location for the certificate. To set the `location` attribute: *…
- `--private-key-file`: Private key data in PEM-encoded form. Use a full or relative path to a local…
- `--certificate-file`: Certificate data in PEM-encoded form. Use a full or relative path to a local…
- `--domains`: Public domain name(s) to create a certificate for. * If a DNS authorization is…

Flags: `--async`, `--description`, `--dns-authorizations`, `--issuance-config`, `--labels`, `--scope`, `--tags`

### `delete`  ⚠️ write

Delete a certificate.

```bash
gcloud certificate-manager certificates delete CERTIFICATE
```

- `--location`: The Cloud location for the certificate. To set the `location` attribute: *…

Flags: `--async`

### `describe`

Describe an existing certificate.

```bash
gcloud certificate-manager certificates describe CERTIFICATE
gcloud certificate-manager certificates describe my-cert
```

- `--location`: Certificate Manager location. To set the `location` attribute: * provide the…

### `list`

List certificates.

```bash
gcloud certificate-manager certificates list
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a certificate.

```bash
gcloud certificate-manager certificates update CERTIFICATE
```

- `--location`: The Cloud location for the certificate. To set the `location` attribute: *…

Flags: `--async`, `--certificate-file`, `--description`, `--private-key-file` (+3 more: `--help`)
