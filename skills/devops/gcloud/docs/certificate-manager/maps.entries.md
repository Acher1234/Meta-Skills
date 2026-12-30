# `gcloud certificate-manager maps entries`

Manage Certificate Manager certificate map entries. Back to [index](index.md).

### `create`  ⚠️ write

Create a certificate map entry.

```bash
gcloud certificate-manager maps entries create ENTRY (--hostname \| --set-primary)
```

- `--hostname`: A domain name (FQDN), which controls when list of certificates specified in…
- `--set-primary`: The certificate will be used as the default cert if no other certificate in…
- `--location`: The Cloud location for the certificate map entry. To set the `location`…

Flags: `--async`, `--certificates`, `--description`, `--labels`, `--map`

### `delete`  ⚠️ write

Delete a certificate map entry.

```bash
gcloud certificate-manager maps entries delete ENTRY
```

- `--location`: The Cloud location for the certificate map entry. To set the `location`…

Flags: `--async`, `--map`

### `describe`

Describe an existing certificate map entry.

```bash
gcloud certificate-manager maps entries describe ENTRY
```

- `--location`: The Cloud location for the certificate map entry. To set the `location`…

Flags: `--map`

### `list`

List certificate map entries.

```bash
gcloud certificate-manager maps entries list --map
```

- `--map`: ID of the certificate map or fully qualified identifier for the certificate…
- `--location`: The Cloud location for the certificate map. To set the `location` attribute: *…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a certificate map entry.

```bash
gcloud certificate-manager maps entries update ENTRY
```

- `--location`: The Cloud location for the certificate map entry. To set the `location`…

Flags: `--async`, `--certificates`, `--description`, `--map` (+3 more: `--help`)
