# `gcloud infra-manager deployments`

Manage Deployment resources. Back to [index](index.md).

### `apply`  ⚠️ write

Create or update a deployment.

```bash
gcloud infra-manager deployments apply DEPLOYMENT
gcloud infra-manager deployments apply projects/p1/locations/us-central1/deployments/my-deployment --gcs-source="gs://my-bucket" --input-values="project=p1,region=us-central1"
gcloud infra-manager deployments apply projects/p1/locations/us-central1/deployments/my-deployment --git-source-repo="https://github.com/examples/repository.git" --git-source-directory="staging/compute" --git-source-ref="mainline"
```

- `--location`: The Cloud location for the deployment. To set the `location` attribute: *…
- `--gcs-source`: URI of an object in Google Cloud Storage. e.g. `gs://{bucket}/{object}`…
- `--input-values`: Input variable values for the Terraform blueprint. It only accepts (key,…
- `--git-source-repo`: Repository URL. Example: 'https://github.com/examples/repository.git' Use in…
- `--git-source-directory`: Subdirectory inside the repository. Example: 'staging/my-package' Use in…

Flags: `--annotations`, `--artifacts-gcs-bucket`, `--async`, `--git-source-ref`, `--ignore-file`, `--import-existing-resources`, `--inputs-file`, `--labels`, `--local-source`, `--quota-validation`, `--service-account`, `--tf-version-constraint`, `--worker-pool`

### `delete`  ⚠️ write

Delete deployments.

```bash
gcloud infra-manager deployments delete DEPLOYMENT
gcloud infra-manager deployments delete projects/example-project/locations/us-central1/deployments/example-deployment
```

- `--location`: locations TBD To set the `location` attribute: * provide the argument…

Flags: `--async`, `--delete-policy`

### `describe`

Describe deployments.

```bash
gcloud infra-manager deployments describe DEPLOYMENT
gcloud infra-manager deployments describe projects/p1/locations/us-central1/deployments/example-deployment
```

- `--location`: locations TBD To set the `location` attribute: * provide the argument…

### `export-lock`  ⚠️ write

Exports lock info of a deployment.

```bash
gcloud infra-manager deployments export-lock DEPLOYMENT
gcloud infra-manager deployments export-lock projects/p1/locations/us-central1/deployments/my-deployment
```

- `--location`: The Cloud location for the deployment. To set the `location` attribute: *…

### `export-statefile`  ⚠️ write

Export a terraform state file.

```bash
gcloud infra-manager deployments export-statefile DEPLOYMENT
gcloud infra-manager deployments export-statefile projects/p1/locations/us-central1/deployments/my-deployment
```

- `--location`: The Cloud location for the deployment. To set the `location` attribute: *…

Flags: `--draft`, `--file`

### `import-statefile`  ⚠️ write

Import a terraform state file.

```bash
gcloud infra-manager deployments import-statefile DEPLOYMENT --lock-id
gcloud infra-manager deployments import-statefile projects/p1/locations/us-central1/deployments/my-deployment --lock-id=1658343229583347
```

- `--lock-id`: Lock ID of the lock file to verify person importing owns lock.
- `--location`: The Cloud location for the deployment. To set the `location` attribute: *…

Flags: `--file`

### `list`

List deployments.

```bash
gcloud infra-manager deployments list
gcloud infra-manager deployments list --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `lock`  ⚠️ write

Locks the deployment.

```bash
gcloud infra-manager deployments lock DEPLOYMENT
gcloud infra-manager deployments lock projects/p1/locations/us-central1/deployments/my-deployment
```

- `--location`: The Cloud location for the deployment. To set the `location` attribute: *…

Flags: `--async`

### `unlock`  ⚠️ write

Unlocks the deployment.

```bash
gcloud infra-manager deployments unlock DEPLOYMENT --lock-id
gcloud infra-manager deployments unlock projects/p1/locations/us-central1/deployments/my-deployment --lock-id=1234
```

- `--lock-id`: Lock ID of the lock file to verify person importing owns lock.
- `--location`: The Cloud location for the deployment. To set the `location` attribute: *…

Flags: `--async`
