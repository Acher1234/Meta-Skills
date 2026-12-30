# `gcloud domains registrations google-domains-dns`

Manage deprecated Google Domains DNS configuration. Back to [index](index.md).

### `export-dns-record-sets`  ⚠️ write

Export your registration's Google Domains DNS zone's record-sets into a file.

```bash
gcloud domains registrations google-domains-dns export-dns-record-sets REGISTRATION --records-file
```

- `--records-file`: File to which record-sets should be exported.

Flags: `--zone-file-format`

### `get-forwarding-config`

Get forwarding configuration of a specific Cloud Domains registration.

```bash
gcloud domains registrations google-domains-dns get-forwarding-config REGISTRATION
```
