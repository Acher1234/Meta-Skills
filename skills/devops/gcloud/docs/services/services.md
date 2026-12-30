# `gcloud services`

List, enable and disable APIs and services. Back to [index](index.md).

### `disable`  ⚠️ write

Disable a service for consumption for a project.

```bash
gcloud services disable SERVICE …
```

Flags: `--async`, `--force`

### `enable`  ⚠️ write

Enables a service for consumption for a project.

```bash
gcloud services enable SERVICE …
gcloud services enable my-consumed-service
gcloud services enable my-consumed-service --async
```

- `--async`: Return immediately, without waiting for the operation in progress to complete.

### `list`

List services for a project.

```bash
gcloud services list
```

Flags: `--available`, `--enabled`, `--filter`, `--limit`, `--page-size`, `--sort-by`
