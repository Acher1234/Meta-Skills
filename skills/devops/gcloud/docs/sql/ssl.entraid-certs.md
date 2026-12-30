# `gcloud sql ssl entraid-certs`

Provide commands for managing Entra ID certificates of Cloud SQL instances. Back to [index](index.md).

### `create`  ⚠️ write

Create an Entra ID certificate for a Cloud SQL instance.

```bash
gcloud sql ssl entraid-certs create --instance
```

- `--instance`: Cloud SQL instance ID.

Flags: `--async`

### `list`

List all Entra ID certificates for a Cloud SQL instance.

```bash
gcloud sql ssl entraid-certs list --instance
```

- `--instance`: Cloud SQL instance ID.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `rollback`  ⚠️ write

Roll back to the previous Entra ID certificate for a Cloud SQL instance.

```bash
gcloud sql ssl entraid-certs rollback --instance
```

- `--instance`: Cloud SQL instance ID.

Flags: `--async`

### `rotate`  ⚠️ write

Rotate in the upcoming Entra ID certificate for a Cloud SQL instance.

```bash
gcloud sql ssl entraid-certs rotate --instance
```

- `--instance`: Cloud SQL instance ID.

Flags: `--async`
