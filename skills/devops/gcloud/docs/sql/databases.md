# `gcloud sql databases`

Provide commands for managing databases of Cloud SQL instances. Back to [index](index.md).

### `create`  ⚠️ write

Creates a database for a Cloud SQL instance.

```bash
gcloud sql databases create DATABASE --instance
```

- `--instance`: Cloud SQL instance ID.

Flags: `--async`, `--charset`, `--collation`

### `delete`  ⚠️ write

Deletes a Cloud SQL database.

```bash
gcloud sql databases delete DATABASE --instance
```

- `--instance`: Cloud SQL instance ID.

### `describe`

Displays configuration and metadata about a Cloud SQL database.

```bash
gcloud sql databases describe DATABASE --instance
```

- `--instance`: Cloud SQL instance ID.

### `list`

Lists databases for a Cloud SQL instance.

```bash
gcloud sql databases list --instance
```

- `--instance`: Cloud SQL instance ID.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `patch`  ⚠️ write

Patches the settings of a Cloud SQL database.

```bash
gcloud sql databases patch DATABASE --instance
```

- `--instance`: Cloud SQL instance ID.

Flags: `--charset`, `--collation`, `--diff`
