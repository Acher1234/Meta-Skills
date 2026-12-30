# `gcloud dataproc clusters`

Create and manage Dataproc clusters. Back to [index](index.md).

### `create`  ⚠️ write

Create a cluster.

```bash
gcloud dataproc clusters create CLUSTER
gcloud dataproc clusters create my-cluster --region=us-central1
```

- `--zone`: The compute zone (such as `us-central1-a`) for the cluster. If empty and…
- `--region`: Dataproc region for the cluster. Each Dataproc region constitutes an…

Flags: `--action-on-failed-primary-workers`, `--async`, `--auto-zone-exclude-zones`, `--autoscaling-policy`, `--bucket`, `--cluster-type`, `--confidential-compute`, `--confidential-compute-type`, `--dataproc-metastore`, `--delete-expiration-time`, `--delete-max-age`, `--delete-max-idle`, `--driver-pool-accelerator`, `--driver-pool-boot-disk-size`, `--driver-pool-boot-disk-type`, `--driver-pool-id`, `--driver-pool-local-ssd-interface`, `--driver-pool-machine-type`, `--driver-pool-min-cpu-platform`, `--driver-pool-size` (+101 more: `--help`)

### `delete`  ⚠️ write

Delete a cluster.

```bash
gcloud dataproc clusters delete CLUSTER
gcloud dataproc clusters delete my-cluster --region=us-central1
```

- `--region`: Dataproc region for the cluster. Each Dataproc region constitutes an…

Flags: `--async`

### `describe`

View the details of a cluster.

```bash
gcloud dataproc clusters describe CLUSTER
gcloud dataproc clusters describe my-cluster --region=us-central1
```

- `--region`: Dataproc region for the cluster. Each Dataproc region constitutes an…

### `diagnose`  ⚠️ write

Run a detailed diagnostic on a cluster.

```bash
gcloud dataproc clusters diagnose CLUSTER
gcloud dataproc clusters diagnose my-cluster --region=us-central1
```

- `--region`: Dataproc region for the cluster. Each Dataproc region constitutes an…

Flags: `--end-time`, `--job-ids`, `--start-time`, `--tarball-access`, `--tarball-gcs-dir`, `--yarn-application-ids`

### `export`

Export a cluster.

```bash
gcloud dataproc clusters export CLUSTER
gcloud dataproc clusters export my-cluster --region=us-central1 --destination=cluster.yaml
gcloud dataproc clusters export my-cluster --region=us-central1
```

- `--region`: Dataproc region for the cluster. Each Dataproc region constitutes an…
- `--destination`: Path to a YAML file where the configuration will be exported. Alternatively,…

### `get-iam-policy`

Get IAM policy for a cluster.

```bash
gcloud dataproc clusters get-iam-policy CLUSTER
```

- `--region`: Dataproc region for the cluster. Each Dataproc region constitutes an…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `import`  ⚠️ write

Import a cluster.

```bash
gcloud dataproc clusters import CLUSTER
gcloud dataproc clusters import my-cluster --region=us-central1 --source=cluster.yaml
gcloud dataproc clusters import my-cluster --region=us-central1
```

- `--region`: Dataproc region for the cluster. Each Dataproc region constitutes an…
- `--source`: Path to a YAML file containing configuration export data. Alternatively, you…

Flags: `--async`

### `list`

View a list of clusters in a project.

```bash
gcloud dataproc clusters list
```

- `--region`: Dataproc region to use. Each Dataproc region constitutes an independent…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `set-iam-policy`  ⚠️ write

Set IAM policy for a cluster.

```bash
gcloud dataproc clusters set-iam-policy CLUSTER POLICY_FILE
```

- `--region`: Dataproc region for the cluster. Each Dataproc region constitutes an…

### `start`  ⚠️ write

Start a cluster.

```bash
gcloud dataproc clusters start CLUSTER
gcloud dataproc clusters start my-cluster --region=us-central1
```

- `--region`: Dataproc region for the cluster. Each Dataproc region constitutes an…

Flags: `--async`

### `stop`  ⚠️ write

Stop a cluster.

```bash
gcloud dataproc clusters stop CLUSTER
gcloud dataproc clusters stop my-cluster --region=us-central1
```

- `--region`: Dataproc region for the cluster. Each Dataproc region constitutes an…

Flags: `--async`

### `update`  ⚠️ write

Update labels and/or the number of worker nodes in a cluster.

```bash
gcloud dataproc clusters update CLUSTER
```

- `--region`: Dataproc region for the cluster. Each Dataproc region constitutes an…

Flags: `--async`, `--autoscaling-policy`, `--delete-expiration-time`, `--delete-max-age`, `--delete-max-idle`, `--disable-autoscaling`, `--graceful-decommission-timeout`, `--identity-config-file`, `--min-secondary-worker-fraction`, `--num-secondary-workers`, `--num-workers`, `--secondary-worker-flexible-config`, `--stop-expiration-time`, `--stop-max-age`, `--stop-max-idle`, `--worker-flexible-config` (+9 more: `--help`)
