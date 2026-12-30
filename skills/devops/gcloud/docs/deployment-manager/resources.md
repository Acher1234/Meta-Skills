# `gcloud deployment-manager resources`

Commands for Deployment Manager resources. Back to [index](index.md).

### `describe`

Provide information about a resource.

```bash
gcloud deployment-manager resources describe RESOURCE
gcloud deployment-manager resources describe --deployment=my-deployment my-resource-name
```

- `--deployment`: Deployment name

### `list`

List resources in a deployment.

```bash
gcloud deployment-manager resources list
gcloud deployment-manager resources list --deployment=my-deployment
gcloud deployment-manager resources list --deployment=my-deployment --simple-list
```

- `--deployment`: Deployment name
- `--simple-list`: Changes the --format flag to print the resource IDs. Otherwise either the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
