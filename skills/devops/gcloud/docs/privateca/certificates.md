# `gcloud privateca certificates`

Manage certificates. Back to [index](index.md).

### `create`  ⚠️ write

Create a new certificate.

```bash
gcloud privateca certificates create [CERTIFICATE] (--cert-output-file \| --validate-only)
```

- `--cert-output-file`: The path where the resulting PEM-encoded certificate chain file should be…
- `--validate-only`: If this flag is set, the certificate resource will not be persisted and the…

Flags: `--ca`, `--csr`, `--dns-san`, `--email-san`, `--extended-key-usages`, `--generate-key`, `--ip-san`, `--is-ca-cert`, `--issuer-location`, `--issuer-pool`, `--key-algorithm`, `--key-output-file`, `--key-usages`, `--kms-key`, `--kms-key-version`, `--kms-keyring`, `--kms-location`, `--kms-project`, `--labels`, `--max-chain-length` (+19 more: `--help`)

### `describe`

Get metadata for a certificate.

```bash
gcloud privateca certificates describe CERTIFICATE
gcloud privateca certificates describe frontend-server-tls --issuer-pool=my-pool --issuer-location=us-west1
gcloud privateca certificates describe frontend-server-tls --issuer-pool=my-pool --issuer-location=us-west1 --format="value(pemCertificate)" > ./frontend-server-tls.crt
```

- `--issuer-pool`: The ID of the issuing CA Pool. To set the `issuer-pool` attribute: * provide…
- `--issuer-location`: The location of the CERTIFICATE. To set the `issuer-location` attribute: *…

### `export`

Export a pem-encoded certificate to a file.

```bash
gcloud privateca certificates export CERTIFICATE --output-file
```

- `--output-file`: The path where the resulting PEM-encoded certificate will be written.

Flags: `--include-chain`, `--issuer-location`, `--issuer-pool`

### `list`

List certificates within a project.

```bash
gcloud privateca certificates list
```

- `--location`: The location of the CA_POOL. To set the `location` attribute: * provide the…

Flags: `--filter`, `--issuer-pool`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `revoke`  ⚠️ write

Revoke a certificate.

```bash
gcloud privateca certificates revoke (--serial-number)
```

- `--serial-number`: The serial number of the certificate.

Flags: `--certificate`, `--issuer-location`, `--issuer-pool`, `--reason`

### `update`  ⚠️ write

Update an existing certificate.

```bash
gcloud privateca certificates update CERTIFICATE
```

Flags: `--issuer-location`, `--issuer-pool` (+3 more: `--help`)
