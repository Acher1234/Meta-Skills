# `gcloud compute os-config patch-deployments`

Manage guest OS patch deployments for Compute Engine VM instances. Back to [index](index.md).

### `create`  ⚠️ write

Create a patch deployment for a project.

```bash
gcloud compute os-config patch-deployments create PATCH_DEPLOYMENT_ID --file
gcloud compute os-config patch-deployments create patch-deployment-1 --file=path_to_config_file
```

- `--file`: The JSON or YAML file with the patch deployment to create. For information…

### `delete`  ⚠️ write

Delete the specified patch deployment.

```bash
gcloud compute os-config patch-deployments delete PATCH_DEPLOYMENT
gcloud compute os-config patch-deployments delete patch-deployment-1
```

### `describe`

Describe the specified patch deployment.

```bash
gcloud compute os-config patch-deployments describe PATCH_DEPLOYMENT
gcloud compute os-config patch-deployments describe patch-deployment-1
```

### `list`

List patch deployments in a project.

```bash
gcloud compute os-config patch-deployments list
gcloud compute os-config patch-deployments list
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `pause`  ⚠️ write

Pause patch deployment in a project.

```bash
gcloud compute os-config patch-deployments pause PATCH_DEPLOYMENT
gcloud compute os-config patch-deployments pause patch-deployment-1
```

### `resume`  ⚠️ write

Resume patch deployment in a project.

```bash
gcloud compute os-config patch-deployments resume PATCH_DEPLOYMENT
gcloud compute os-config patch-deployments resume patch-deployment-1
```

### `update`  ⚠️ write

Update patch deployment in a project.

```bash
gcloud compute os-config patch-deployments update PATCH_DEPLOYMENT_ID --file
gcloud compute os-config patch-deployments update patch-deployment-1 --file=path_to_config_file
```

- `--file`: The JSON or YAML file with the patch deployment to update. For information…
