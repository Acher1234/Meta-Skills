# `gcloud privateca roots`

Manage root certificate authorities. Back to [index](index.md).

### `create`  ⚠️ write

Create a new root certificate authority.

```bash
gcloud privateca roots create CERTIFICATE_AUTHORITY
```

- `--location`: The location of the Certificate Authority. To set the `location` attribute: *…

Flags: `--auto-enable`, `--bucket`, `--custom-aia-urls`, `--custom-cdp-urls`, `--dns-san`, `--email-san`, `--extended-key-usages`, `--from-ca`, `--ip-san`, `--key-algorithm`, `--key-usages`, `--kms-key`, `--kms-key-version`, `--kms-keyring`, `--kms-location`, `--kms-project`, `--labels`, `--max-chain-length`, `--name-constraints-critical`, `--name-excluded-dns` (+14 more: `--help`)

### `delete`  ⚠️ write

Delete a Root Certificate Authority.

```bash
gcloud privateca roots delete CERTIFICATE_AUTHORITY
```

- `--location`: The location of the CERTIFICATE_AUTHORITY. To set the `location` attribute: *…

Flags: `--ignore-active-certificates`, `--ignore-dependent-resources`, `--pool`, `--skip-grace-period`

### `describe`

Get metadata for a root Certificate Authority.

```bash
gcloud privateca roots describe CERTIFICATE_AUTHORITY
gcloud privateca roots describe server-tls-1 --location=us-west1 --pool=my-pool
gcloud privateca roots describe prod-root --location=us-west1 --pool=my-pool --format="value(pemCaCertificates)" > ./prod-root.crt
```

- `--location`: The location of the CERTIFICATE_AUTHORITY. To set the `location` attribute: *…
- `--pool`: The ID of the CA Pool. To set the `pool` attribute: * provide the argument…

### `disable`  ⚠️ write

Disable a root certificate authority.

```bash
gcloud privateca roots disable CERTIFICATE_AUTHORITY
```

- `--location`: The location of the CERTIFICATE_AUTHORITY. To set the `location` attribute: *…

Flags: `--ignore-dependent-resources`, `--pool`

### `enable`  ⚠️ write

Enable a root certificate authority.

```bash
gcloud privateca roots enable CERTIFICATE_AUTHORITY
```

- `--location`: The location of the CERTIFICATE_AUTHORITY. To set the `location` attribute: *…

Flags: `--pool`

### `list`

List root certificate authorities.

```bash
gcloud privateca roots list
```

- `--location`: Location of the certificate authorities. If omitted, root CAs across all…

Flags: `--filter`, `--limit`, `--page-size`, `--pool`, `--sort-by`, `--uri`

### `undelete`  ⚠️ write

Undelete a root Certificate Authority.

```bash
gcloud privateca roots undelete CERTIFICATE_AUTHORITY
```

- `--location`: The location of the CERTIFICATE_AUTHORITY. To set the `location` attribute: *…

Flags: `--pool`

### `update`  ⚠️ write

Update an existing root certificate authority.

```bash
gcloud privateca roots update CERTIFICATE_AUTHORITY
```

- `--location`: The location of the CERTIFICATE_AUTHORITY. To set the `location` attribute: *…

Flags: `--pool` (+3 more: `--help`)
