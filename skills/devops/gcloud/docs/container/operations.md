# `gcloud container operations`

Get and list operations for Google Kubernetes Engine clusters. Back to [index](index.md).

### `cancel`  ⚠️ write

Cancel a running operation.

```bash
gcloud container operations cancel OPERATION_ID
gcloud container operations cancel sample-operation-id
```

- `--location`: Compute zone or region (e.g. us-central1-a or us-central1) for the cluster.…
- `--region`: Compute region (e.g. us-central1) for a regional cluster. Overrides the…
- `--zone`: Compute zone (e.g. us-central1-a) for a zonal cluster. Overrides the default…

### `describe`

Describe an operation.

```bash
gcloud container operations describe OPERATION_ID
gcloud container operations describe sample-operation-id
```

- `--location`: Compute zone or region (e.g. us-central1-a or us-central1) for the cluster.…
- `--region`: Compute region (e.g. us-central1) for a regional cluster. Overrides the…
- `--zone`: Compute zone (e.g. us-central1-a) for a zonal cluster. Overrides the default…

### `list`

List operations for container clusters.

```bash
gcloud container operations list
gcloud container operations list
```

- `--location`: Compute zone or region (e.g. us-central1-a or us-central1) for the cluster.…
- `--region`: Compute region (e.g. us-central1) for a regional cluster. Overrides the…
- `--zone`: Compute zone (e.g. us-central1-a) for a zonal cluster. Overrides the default…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `wait`

Poll an operation for completion.

```bash
gcloud container operations wait OPERATION_ID
gcloud container operations wait sample-operation-id
```

- `--location`: Compute zone or region (e.g. us-central1-a or us-central1) for the cluster.…
- `--region`: Compute region (e.g. us-central1) for a regional cluster. Overrides the…
- `--zone`: Compute zone (e.g. us-central1-a) for a zonal cluster. Overrides the default…
