# `gcloud deployment-manager deployments`

Commands for Deployment Manager deployments. Back to [index](index.md).

### `cancel-preview`  ⚠️ write

Cancel a pending or running deployment preview.

```bash
gcloud deployment-manager deployments cancel-preview DEPLOYMENT_NAME
gcloud deployment-manager deployments cancel-preview my-deployment
gcloud deployment-manager deployments cancel-preview my-deployment --async
```

- `--async`: Return immediately, without waiting for the operation in progress to complete.

Flags: `--fingerprint`

### `create`  ⚠️ write

Create a deployment.

```bash
gcloud deployment-manager deployments create DEPLOYMENT_NAME (--composite-type \| --config \| --template)
gcloud deployment-manager deployments create my-deployment --config=config.yaml --description="My deployment"
gcloud deployment-manager deployments create my-deployment   --template=template.{jinja|py}   --properties="string-key:'string-value',integer-key:12345"
```

- `--composite-type`: Name of a composite type to deploy. For an example of creating and deploying a…
- `--config`: Filename of a top-level yaml config that specifies resources to deploy. For a…
- `--template`: Filename of a top-level jinja or python config template.
- `--description`: Optional description of the deployment to insert.
- `--properties`: A comma separated, key:value, map to be used when deploying a template file or…

Flags: `--async`, `--automatic-rollback-on-error`, `--labels`, `--preview`

### `delete`  ⚠️ write

Delete a deployment.

```bash
gcloud deployment-manager deployments delete DEPLOYMENT_NAME …
gcloud deployment-manager deployments delete my-deployment
gcloud deployment-manager deployments delete my-deployment --async
```

- `--async`: Return immediately, without waiting for the operation in progress to complete.

Flags: `--delete-policy`

### `describe`

Provide information about a deployment.

```bash
gcloud deployment-manager deployments describe DEPLOYMENT_NAME
gcloud deployment-manager deployments describe my-deployment
```

### `list`

List deployments in a project.

```bash
gcloud deployment-manager deployments list
gcloud deployment-manager deployments list
gcloud deployment-manager deployments list --simple-list
```

- `--simple-list`: Changes the --format flag to print the resource IDs. Otherwise either the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `stop`  ⚠️ write

Stop a pending or running deployment update or creation.

```bash
gcloud deployment-manager deployments stop DEPLOYMENT_NAME
gcloud deployment-manager deployments stop my-deployment
gcloud deployment-manager deployments stop my-deployment --async
```

- `--async`: Return immediately, without waiting for the operation in progress to complete.

Flags: `--fingerprint`

### `update`  ⚠️ write

Update a deployment based on a provided config file.

```bash
gcloud deployment-manager deployments update DEPLOYMENT_NAME
gcloud deployment-manager deployments update my-deployment --config=new_config.yaml
gcloud deployment-manager deployments update my-deployment --template=new_config.{jinja|py}
```

- `--config`: Filename of a top-level yaml config that specifies resources to deploy. For a…
- `--template`: Filename of a top-level jinja or python config template.

Flags: `--async`, `--composite-type`, `--create-policy`, `--delete-policy`, `--description`, `--fingerprint`, `--preview`, `--properties` (+2 more: `--help`)
