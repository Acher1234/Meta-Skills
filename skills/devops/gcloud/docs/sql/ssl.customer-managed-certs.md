# `gcloud sql ssl customer-managed-certs`

Provide commands for managing customer managed certificates of Cloud SQL instances. Back to [index](index.md).

### `delete`  ⚠️ write

Delete a customer managed certificate bundle for a Cloud SQL instance.

```bash
gcloud sql ssl customer-managed-certs delete BUNDLE --instance
gcloud sql ssl customer-managed-certs delete bundle1 --instance=my-instance
```

- `--instance`: Cloud SQL instance ID.

Flags: `--async`, `--endpoint-mode`

### `list`

List all customer managed certificate bundles for a Cloud SQL instance.

```bash
gcloud sql ssl customer-managed-certs list --instance
gcloud sql ssl customer-managed-certs list --instance=my-instance
```

- `--instance`: Cloud SQL instance ID.

Flags: `--endpoint-mode`, `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Create or update a customer managed certificate bundle for a Cloud SQL instance.

```bash
gcloud sql ssl customer-managed-certs update BUNDLE --instance
gcloud sql ssl customer-managed-certs update bundle1 --instance=my-instance --allow-missing --intent=PG_LOGICAL --server-ca-file=/path/to/server_ca.pem --client-cert-file=/path/to/client_cert.pem --client-key-file=/path/to/client_key.pem --primary-dns=primary.example.com --primary-ipv4-address=10.0.0.1
gcloud sql ssl customer-managed-certs update bundle1 --instance=my-instance --update-mask=primary_dns_record.ipv4_address,customer_managed_certificates --primary-ipv4-address=10.0.0.2 --client-cert-file=/path/to/new_client_cert.pem
```

- `--instance`: Cloud SQL instance ID.
- `--allow-missing`: If set, and the customer managed certificate bundle configuration is not…
- `--intent`: Intent for the customer managed certificate bundle configuration. _INTENT_…
- `--server-ca-file`: Path to a PEM-encoded file containing the peer server CA certificate.
- `--client-cert-file`: Path to a PEM-encoded file containing the peer client certificate.

Flags: `--async`, `--client-key-file`, `--endpoint-mode`, `--primary-dns`, `--primary-ipv4-address` (+1 more: `--help`)
