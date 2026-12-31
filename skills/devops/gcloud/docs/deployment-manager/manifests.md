# `gcloud deployment-manager manifests`

Commands for Deployment Manager manifests. Back to [index](index.md).

### `describe`

Provide information about a manifest.

```bash
gcloud deployment-manager manifests describe [MANIFEST] --deployment
gcloud deployment-manager manifests describe --deployment=my-deployment manifest-name
gcloud deployment-manager manifests describe --deployment=my-deployment
```

- `--deployment`: Deployment name.

### `list`

List manifests in a deployment.

```bash
gcloud deployment-manager manifests list --deployment
gcloud deployment-manager manifests list --deployment=my-deployment
gcloud deployment-manager manifests list --deployment=my-deployment --simple-list
```

- `--deployment`: Deployment name.
- `--simple-list`: Changes the --format flag to print the resource IDs. Otherwise either the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
