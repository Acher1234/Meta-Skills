# `gcloud sql blue-green-deployments`

Provide commands for managing Cloud SQL blue-green deployments. Back to [index](index.md).

### `create`  ⚠️ write

Creates a Cloud SQL blue-green deployment.

```bash
gcloud sql blue-green-deployments create DEPLOYMENT --source-instance
gcloud sql blue-green-deployments create my-deployment --source-instance=my-instance --region=us-central1
gcloud sql blue-green-deployments create my-deployment --source-instance=my-instance --target-database-version=POSTGRES_15 --region=us-central1
```

- `--source-instance`: Cloud SQL instance to be used as source for the blue-green deployment.
- `--region`: Regional location (e.g. asia-east1, us-east1). See the full list of regions at…
- `--target-database-version`: Database version for the target instance, for major version upgrade.

Flags: `--async`, `--description`

### `delete`  ⚠️ write

Deletes a Cloud SQL blue-green deployment.

```bash
gcloud sql blue-green-deployments delete DEPLOYMENT
gcloud sql blue-green-deployments delete my-deployment --region=us-central1
gcloud sql blue-green-deployments delete my-deployment --region=us-central1 --delete-old-source
```

- `--region`: Regional location (e.g. asia-east1, us-east1). See the full list of regions at…
- `--delete-old-source`: Delete the old source instance. This flag is only applicable when deleting a…

Flags: `--async`

### `describe`

Retrieves information about a Cloud SQL blue-green deployment.

```bash
gcloud sql blue-green-deployments describe DEPLOYMENT
gcloud sql blue-green-deployments describe my-deployment --region=us-central1
gcloud sql blue-green-deployments describe my-deployment --region=us-central1 --show-config-diff
```

- `--region`: Regional location (e.g. asia-east1, us-east1). See the full list of regions at…
- `--show-config-diff`: Show the configuration difference between source and target instances.

### `list`

Lists Cloud SQL blue-green deployments.

```bash
gcloud sql blue-green-deployments list
gcloud sql blue-green-deployments list --region=us-central1
```

- `--region`: Regional location (e.g. asia-east1, us-east1). See the full list of regions at…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `switchover`  ⚠️ write

Performs switchover for a Cloud SQL blue-green deployment.

```bash
gcloud sql blue-green-deployments switchover DEPLOYMENT
gcloud sql blue-green-deployments switchover my-deployment --region=us-central1
```

- `--region`: Regional location (e.g. asia-east1, us-east1). See the full list of regions at…

Flags: `--async`
