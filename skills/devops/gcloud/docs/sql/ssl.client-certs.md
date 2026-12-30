# `gcloud sql ssl client-certs`

Provide commands for managing client certificates of Cloud SQL instances. Back to [index](index.md).

### `create`  ⚠️ write

Create a client certificate for a Cloud SQL instance.

```bash
gcloud sql ssl client-certs create COMMON_NAME CERT_FILE --instance
```

- `--instance`: Cloud SQL instance ID.

### `delete`  ⚠️ write

Delete a client certificate for a Cloud SQL instance.

```bash
gcloud sql ssl client-certs delete COMMON_NAME --instance
```

- `--instance`: Cloud SQL instance ID.

Flags: `--async`

### `describe`

Retrieve information about a client cert for a Cloud SQL instance.

```bash
gcloud sql ssl client-certs describe COMMON_NAME --instance
```

- `--instance`: Cloud SQL instance ID.

### `list`

List all client certs for a Cloud SQL instance.

```bash
gcloud sql ssl client-certs list --instance
```

- `--instance`: Cloud SQL instance ID.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
