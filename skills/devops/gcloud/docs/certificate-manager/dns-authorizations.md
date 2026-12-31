# `gcloud certificate-manager dns-authorizations`

Manage Certificate Manager DNS authorizations. Back to [index](index.md).

### `create`  ⚠️ write

Create a DNS Authorization.

```bash
gcloud certificate-manager dns-authorizations create DNS_AUTHORIZATION --domain
gcloud certificate-manager dns-authorizations create my-authorization --domain=host.example.com
```

- `--domain`: Public domain name to create an authorization for.
- `--location`: Certificate Manager location. To set the `location` attribute: * provide the…

Flags: `--async`, `--description`, `--labels`, `--tags`, `--type`

### `delete`  ⚠️ write

Delete a DNS Authorization.

```bash
gcloud certificate-manager dns-authorizations delete DNS_AUTHORIZATION
gcloud certificate-manager dns-authorizations delete my-authorization
```

- `--location`: Certificate Manager location. To set the `location` attribute: * provide the…

Flags: `--async`

### `describe`

Show details about a DNS Authorization.

```bash
gcloud certificate-manager dns-authorizations describe DNS_AUTHORIZATION
gcloud certificate-manager dns-authorizations describe my-authorization
```

- `--location`: Certificate Manager location. To set the `location` attribute: * provide the…

### `list`

List all DNS Authorizations in a project.

```bash
gcloud certificate-manager dns-authorizations list
gcloud certificate-manager dns-authorizations list
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a DNS Authorization.

```bash
gcloud certificate-manager dns-authorizations update DNS_AUTHORIZATION
gcloud certificate-manager dns-authorizations update my-authorization
```

- `--location`: Certificate Manager location. To set the `location` attribute: * provide the…

Flags: `--async`, `--description` (+3 more: `--help`)
