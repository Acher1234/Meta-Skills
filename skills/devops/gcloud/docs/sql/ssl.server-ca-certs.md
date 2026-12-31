# `gcloud sql ssl server-ca-certs`

Provide commands for managing server CA certs of Cloud SQL instances. Back to [index](index.md).

### `create`  ⚠️ write

Create a server CA cert for a Cloud SQL instance.

```bash
gcloud sql ssl server-ca-certs create --instance
```

- `--instance`: Cloud SQL instance ID.

Flags: `--async`

### `list`

List all server CA certs for a Cloud SQL instance.

```bash
gcloud sql ssl server-ca-certs list --instance
```

- `--instance`: Cloud SQL instance ID.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `rollback`  ⚠️ write

Roll back to the previous server CA cert for a Cloud SQL instance.

```bash
gcloud sql ssl server-ca-certs rollback --instance
```

- `--instance`: Cloud SQL instance ID.

Flags: `--async`

### `rotate`  ⚠️ write

Rotate in the upcoming server CA cert for a Cloud SQL instance.

```bash
gcloud sql ssl server-ca-certs rotate --instance
```

- `--instance`: Cloud SQL instance ID.

Flags: `--async`
