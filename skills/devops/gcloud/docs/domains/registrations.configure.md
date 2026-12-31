# `gcloud domains registrations configure`

Configure Cloud Domains registrations' management, DNS or contact settings. Back to [index](index.md).

### `contacts`  ⚠️ write

Configure contact settings of a Cloud Domains registration.

```bash
gcloud domains registrations configure contacts REGISTRATION
```

Flags: `--async`, `--contact-data-from-file`, `--contact-privacy`, `--notices`, `--validate-only`

### `dns`  ⚠️ write

Configure DNS settings of a Cloud Domains registration.

```bash
gcloud domains registrations configure dns REGISTRATION
```

Flags: `--async`, `--cloud-dns-zone`, `--disable-dnssec`, `--dns-settings-from-file`, `--name-servers`, `--unsafe-dns-update`, `--use-google-domains-dns`, `--validate-only`

### `management`  ⚠️ write

Configure management settings of a Cloud Domains registration.

```bash
gcloud domains registrations configure management REGISTRATION
```

Flags: `--async`, `--preferred-renewal-method`, `--transfer-lock-state`
