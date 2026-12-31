# `gcloud deployment-manager operations`

Commands for Deployment Manager operations. Back to [index](index.md).

### `describe`

Provide information about an operation.

```bash
gcloud deployment-manager operations describe OPERATION_NAME
gcloud deployment-manager operations describe operation-name
```

### `list`

List operations in a project.

```bash
gcloud deployment-manager operations list
gcloud deployment-manager operations list
gcloud deployment-manager operations list --simple-list
```

- `--simple-list`: Changes the --format flag to print the resource IDs. Otherwise either the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `wait`

Wait for all operations specified to complete before returning.

```bash
gcloud deployment-manager operations wait OPERATION_NAME …
gcloud deployment-manager operations wait operation-name
gcloud deployment-manager operations wait operation-one operation-two operation-three
```
