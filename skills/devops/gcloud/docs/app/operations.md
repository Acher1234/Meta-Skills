# `gcloud app operations`

View and manage your App Engine Operations. Back to [index](index.md).

### `describe`

Describes the operation.

```bash
gcloud app operations describe OPERATION
gcloud app operations describe o1
```

### `list`

List the operations.

```bash
gcloud app operations list
gcloud app operations list
gcloud app operations list --limit=100
```

- `--limit`: Maximum number of resources to list. The default is *unlimited*. This flag…

Flags: `--filter`, `--page-size`, `--pending`, `--sort-by`, `--uri`

### `wait`

Polls an operation until completion.

```bash
gcloud app operations wait OPERATION
gcloud app operations wait o1
```
