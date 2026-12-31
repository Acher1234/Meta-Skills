# `gcloud active-directory domains trusts`

Manage Managed Microsoft AD domains. Back to [index](index.md).

### `create`  ⚠️ write

Create a Microsoft Active Directory Trust between a Managed Microsoft AD domain and another domain.

```bash
gcloud active-directory domains trusts create DOMAIN --target-dns-ip-addresses --target-domain-name
gcloud active-directory domains trusts create my-domain.com --target-domain-name=target-domain.com
```

- `--target-dns-ip-addresses`: Target DNS server IP addresses that can resolve the target domain. Only IPv4…
- `--target-domain-name`: Target domain name for the Managed Microsoft AD Trust.

Flags: `--async`, `--direction`, `--handshake-secret`, `--selective-authentication`, `--type`

### `delete`  ⚠️ write

Delete an Active Directory Trust between a Managed Microsoft AD domain and a target domain.

```bash
gcloud active-directory domains trusts delete DOMAIN --target-domain-name
gcloud active-directory domains trusts delete my-ad-domain.com --target-domain-name=my-target-domain.com
```

- `--target-domain-name`: Target domain name for the Managed Microsoft AD trust you want to delete.

Flags: `--async`

### `update`  ⚠️ write

Update target DNS IP addresses for a Managed Microsoft AD trust.

```bash
gcloud active-directory domains trusts update DOMAIN --target-dns-ip-addresses --target-domain-name
gcloud active-directory domains trusts update  my-domain.com --target-domain-name=my-target-domain.com
```

- `--target-dns-ip-addresses`: DNS server IP addresses that can resolve the target domain. Only IPv4 is…
- `--target-domain-name`: Target domain name for the Managed Microsoft AD trust you want to update.

Flags: `--async`

### `validate-state`  ⚠️ write

Validate the state of a Managed Microsoft AD trust.

```bash
gcloud active-directory domains trusts validate-state DOMAIN --target-domain-name
gcloud active-directory domains trusts validate-state my-domain.com --target-domain-name=my-target-domain.com
```

- `--target-domain-name`: Target domain name of the Managed Microsoft AD Active Directory trust you want…

Flags: `--async`
