# `gcloud workspace-add-ons deployments`

Manage Google Workspace Add-ons Deployments. Back to [index](index.md).

### `create`  ⚠️ write

Create a Google Workspace Add-ons deployment.

```bash
gcloud workspace-add-ons deployments create DEPLOYMENT (--deployment-file \| --deployment-object)
gcloud workspace-add-ons deployments create my-deployment --deployment-file=my-deployment.json
gcloud workspace-add-ons deployments create my-deployment --deployment-object=my-deployment-string
```

- `--deployment-file`: path to the deployment file
- `--deployment-object`: json string of the deploymentObject

### `delete`  ⚠️ write

Delete a Google Workspace Add-ons deployment.

```bash
gcloud workspace-add-ons deployments delete DEPLOYMENT
gcloud workspace-add-ons deployments delete my-deployment
```

Flags: `--etag`

### `describe`

Describe a Google Workspace Add-ons deployment.

```bash
gcloud workspace-add-ons deployments describe DEPLOYMENT
gcloud workspace-add-ons deployments describe my-deployment
```

### `install`  ⚠️ write

Install a Google Workspace Add-ons deployment.

```bash
gcloud workspace-add-ons deployments install DEPLOYMENT
gcloud workspace-add-ons deployments install my-deployment
```

### `install-status`  ⚠️ write

Get the install status of a Google Workspace Add-ons deployment.

```bash
gcloud workspace-add-ons deployments install-status DEPLOYMENT
gcloud workspace-add-ons deployments install-status my-deployment
```

### `list`

List Google Workspace Add-ons deployments.

```bash
gcloud workspace-add-ons deployments list
gcloud workspace-add-ons deployments list
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `replace`  ⚠️ write

Replace a Google Workspace Add-ons deployment.

```bash
gcloud workspace-add-ons deployments replace DEPLOYMENT (--deployment-file \| --deployment-object)
gcloud workspace-add-ons deployments replace my-deployment --deployment-file=my-deployment.json
gcloud workspace-add-ons deployments replace my-deployment --deployment-object=my-deployment-string
```

- `--deployment-file`: path to the deployment file
- `--deployment-object`: json string of the deploymentObject

Flags: `--etag`

### `uninstall`  ⚠️ write

Uninstall a Google Workspace Add-ons deployment.

```bash
gcloud workspace-add-ons deployments uninstall DEPLOYMENT
gcloud workspace-add-ons deployments uninstall my-deployment
```
