# `gcloud domains registrations`

Manage Cloud Domains registrations. Back to [index](index.md).

### `delete`  ⚠️ write

Delete a Cloud Domains registration.

```bash
gcloud domains registrations delete REGISTRATION
```

Flags: `--async`

### `describe`

Describe an existing Cloud Domains registration.

```bash
gcloud domains registrations describe REGISTRATION
```

### `get-register-parameters`

Get register parameters (including availability) of a specific domain.

```bash
gcloud domains registrations get-register-parameters DOMAIN
```

### `initiate-push-transfer`  ⚠️ write

Initiates the push transfer process.

```bash
gcloud domains registrations initiate-push-transfer REGISTRATION
```

Flags: `--async`, `--tag`

### `list`

List Cloud Domains registrations.

```bash
gcloud domains registrations list
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `register`  ⚠️ write

Register a new domain.

```bash
gcloud domains registrations register REGISTRATION
```

Flags: `--async`, `--cloud-dns-zone`, `--contact-data-from-file`, `--contact-privacy`, `--disable-dnssec`, `--labels`, `--name-servers`, `--notices`, `--use-google-domains-dns`, `--validate-only`, `--yearly-price`

### `renew-domain`  ⚠️ write

Renew a recently expired Cloud Domains registration.

```bash
gcloud domains registrations renew-domain REGISTRATION
```

Flags: `--async`, `--validate-only`, `--yearly-price`

### `search-domains`

Search for available domains.

```bash
gcloud domains registrations search-domains DOMAIN_QUERY
```

### `update`  ⚠️ write

Update a Cloud Domains registration.

```bash
gcloud domains registrations update REGISTRATION
```

Flags: `--async` (+3 more: `--help`)
