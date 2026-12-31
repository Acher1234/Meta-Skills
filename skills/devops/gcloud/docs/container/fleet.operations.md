# `gcloud container fleet operations`

Manage Anthos fleet long-running operations. Back to [index](index.md).

### `describe`

Describe a long-running operation.

```bash
gcloud container fleet operations describe OPERATION
gcloud container fleet operations describe OPERATION --location=us-west1
```

- `--location`: Google Cloud location for the operation. To set the `location` attribute: *…

### `list`

List long-running operations.

```bash
gcloud container fleet operations list
gcloud container fleet operations list --location=us-west1
```

- `--location`: The location name.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `wait`

Poll a long-running operation for completion.

```bash
gcloud container fleet operations wait OPERATION
gcloud container fleet operations wait OPERATION --location=us-west1
```

- `--location`: Google Cloud location for the operation. To set the `location` attribute: *…
