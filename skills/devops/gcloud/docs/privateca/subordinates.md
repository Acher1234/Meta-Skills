# `gcloud privateca subordinates`

Manage subordinate certificate authorities. Back to [index](index.md).

### `activate`  ⚠️ write

Activate a subordinate certificate authority awaiting user activation.

```bash
gcloud privateca subordinates activate CERTIFICATE_AUTHORITY (--pem-chain)
```

- `--pem-chain`: A file containing a list of PEM-encoded certificates, starting with the…
- `--location`: The location of the CERTIFICATE_AUTHORITY. To set the `location` attribute: *…

Flags: `--auto-enable`, `--issuer-ca`, `--issuer-location`, `--issuer-pool`, `--pool`

### `create`  ⚠️ write

Create a new subordinate certificate authority.

```bash
gcloud privateca subordinates create CERTIFICATE_AUTHORITY
```

- `--location`: The location of the Certificate Authority. To set the `location` attribute: *…

Flags: `--auto-enable`, `--bucket`, `--create-csr`, `--csr-output-file`, `--custom-aia-urls`, `--custom-cdp-urls`, `--dns-san`, `--email-san`, `--extended-key-usages`, `--from-ca`, `--ip-san`, `--issuer-ca`, `--issuer-location`, `--issuer-pool`, `--key-algorithm`, `--key-usages`, `--kms-key`, `--kms-key-version`, `--kms-keyring`, `--kms-location` (+19 more: `--help`)

### `delete`  ⚠️ write

Delete a subordinate certificate authority.

```bash
gcloud privateca subordinates delete CERTIFICATE_AUTHORITY
```

- `--location`: The location of the CERTIFICATE_AUTHORITY. To set the `location` attribute: *…

Flags: `--ignore-active-certificates`, `--ignore-dependent-resources`, `--pool`, `--skip-grace-period`

### `describe`

Get metadata for a subordinate certificate authority.

```bash
gcloud privateca subordinates describe CERTIFICATE_AUTHORITY
gcloud privateca subordinates describe server-tls-1 --location=us-west1 --pool=my-pool
gcloud privateca subordinates describe server-tls-1 --location=us-west1 --pool=my-pool --format="value(pemCaCertificates)" > ./server-tls-1.crt
```

- `--location`: The location of the CERTIFICATE_AUTHORITY. To set the `location` attribute: *…
- `--pool`: The ID of the CA Pool. To set the `pool` attribute: * provide the argument…

### `disable`  ⚠️ write

Disable a subordinate certificate authority.

```bash
gcloud privateca subordinates disable CERTIFICATE_AUTHORITY
```

- `--location`: The location of the CERTIFICATE_AUTHORITY. To set the `location` attribute: *…

Flags: `--ignore-dependent-resources`, `--pool`

### `enable`  ⚠️ write

Enable a subordinate certificate authority.

```bash
gcloud privateca subordinates enable CERTIFICATE_AUTHORITY
```

- `--location`: The location of the CERTIFICATE_AUTHORITY. To set the `location` attribute: *…

Flags: `--pool`

### `get-csr`

Get the CSR for a subordinate certificate authority that has not yet been activated.

```bash
gcloud privateca subordinates get-csr CERTIFICATE_AUTHORITY
```

- `--location`: The location of the CERTIFICATE_AUTHORITY. To set the `location` attribute: *…

Flags: `--pool`

### `list`

List subordinate certificate authorities.

```bash
gcloud privateca subordinates list
```

- `--location`: Location of the certificate authorities. If omitted, subordinate CAs across…

Flags: `--filter`, `--limit`, `--page-size`, `--pool`, `--sort-by`, `--uri`

### `undelete`  ⚠️ write

Undelete a subordinate certificate authority.

```bash
gcloud privateca subordinates undelete CERTIFICATE_AUTHORITY
```

- `--location`: The location of the CERTIFICATE_AUTHORITY. To set the `location` attribute: *…

Flags: `--pool`

### `update`  ⚠️ write

Update an existing subordinate certificate authority.

```bash
gcloud privateca subordinates update CERTIFICATE_AUTHORITY
```

- `--location`: The location of the CERTIFICATE_AUTHORITY. To set the `location` attribute: *…

Flags: `--pem-chain`, `--pool` (+3 more: `--help`)
