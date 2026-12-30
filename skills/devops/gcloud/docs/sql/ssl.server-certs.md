# `gcloud sql ssl server-certs`

Provide commands for managing server certificates of Cloud SQL instances. Back to [index](index.md).

### `create`  ⚠️ write

Create a server certificate for a Cloud SQL instance.

```bash
gcloud sql ssl server-certs create --instance
```

- `--instance`: Cloud SQL instance ID.

Flags: `--async`

### `list`

List all server certificates for a Cloud SQL instance.

```bash
gcloud sql ssl server-certs list --instance
```

- `--instance`: Cloud SQL instance ID.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `rollback`  ⚠️ write

Roll back to the previous server certificate for a Cloud SQL instance.

```bash
gcloud sql ssl server-certs rollback --instance
```

- `--instance`: Cloud SQL instance ID.

Flags: `--async`

### `rotate`  ⚠️ write

Rotate in the upcoming server certificate for a Cloud SQL instance.

```bash
gcloud sql ssl server-certs rotate --instance
```

- `--instance`: Cloud SQL instance ID.

Flags: `--async`
