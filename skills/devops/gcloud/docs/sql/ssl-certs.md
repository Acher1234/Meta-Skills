# `gcloud sql ssl-certs`

*(DEPRECATED)* Provide commands for managing SSL certificates of Cloud SQL instances. Back to [index](index.md).

### `create`  ⚠️ write

*(DEPRECATED)* Creates an SSL certificate for a Cloud SQL instance.

```bash
gcloud sql ssl-certs create COMMON_NAME CERT_FILE --instance
```

- `--instance`: Cloud SQL instance ID.

### `delete`  ⚠️ write

*(DEPRECATED)* Deletes an SSL certificate for a Cloud SQL instance.

```bash
gcloud sql ssl-certs delete COMMON_NAME --instance
```

- `--instance`: Cloud SQL instance ID.

Flags: `--async`

### `describe`

*(DEPRECATED)* Retrieves information about an SSL cert for a Cloud SQL instance.

```bash
gcloud sql ssl-certs describe COMMON_NAME --instance
```

- `--instance`: Cloud SQL instance ID.

### `list`

*(DEPRECATED)* Lists all SSL certs for a Cloud SQL instance.

```bash
gcloud sql ssl-certs list --instance
```

- `--instance`: Cloud SQL instance ID.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
