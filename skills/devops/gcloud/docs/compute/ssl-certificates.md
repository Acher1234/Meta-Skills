# `gcloud compute ssl-certificates`

List, create, and delete Compute Engine SSL certificate resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a Compute Engine SSL certificate.

```bash
gcloud compute ssl-certificates create NAME (--domains)
gcloud compute ssl-certificates create my-cert --certificate=foo/cert --private-key=foo/pk
```

- `--domains`: List of domains to create a managed certificate for.
- `--region`: Region of the SSL certificate to create. If not specified, you might be…
- `--certificate`: Path to a local certificate file to create a self-managed certificate. The…
- `--private-key`: Path to a local private key file. The private key must be in PEM format and…

Flags: `--description`, `--global`

### `delete`  ⚠️ write

Delete Compute Engine SSL certificates.

```bash
gcloud compute ssl-certificates delete NAME …
gcloud compute ssl-certificates delete my-cert
gcloud compute ssl-certificates delete my-cert1 my-cert2 my-cert3
```

- `--region`: Region of the SSL certificates to delete. If not specified, you might be…

Flags: `--global`

### `describe`

Describe a Compute Engine SSL certificate.

```bash
gcloud compute ssl-certificates describe NAME
gcloud compute ssl-certificates describe my-cert
```

- `--region`: Region of the SSL certificate to describe. If not specified, you might be…

Flags: `--global`

### `list`

List Google Compute Engine SSL certificates.

```bash
gcloud compute ssl-certificates list [NAME …]
gcloud compute ssl-certificates list
gcloud compute ssl-certificates list --uri
```

- `--uri`: Print a list of resource URIs instead of the default output, and change the…

Flags: `--filter`, `--global`, `--limit`, `--page-size`, `--regexp`, `--regions`, `--sort-by`
