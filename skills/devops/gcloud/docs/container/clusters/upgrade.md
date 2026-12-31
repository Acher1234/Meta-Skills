# `gcloud container clusters`

Deploy and teardown Google Kubernetes Engine clusters. Back to [clusters](../clusters.md).

### `upgrade`  ⚠️ write

Upgrade the Kubernetes version of an existing container cluster.

```bash
gcloud container clusters upgrade NAME
gcloud container clusters upgrade sample-cluster --node-pool=pool-1
gcloud container clusters upgrade sample-cluster --node-pool=pool-1 --cluster-version="1.14.7-gke.14"
```

- `--location`: Compute zone or region (e.g. us-central1-a or us-central1) for the cluster.…
- `--region`: Compute region (e.g. us-central1) for a regional cluster. Overrides the…
- `--zone`: Compute zone (e.g. us-central1-a) for a zonal cluster. Overrides the default…
- `--node-pool`: The node pool to upgrade.
- `--cluster-version`: The GKE release version to which to upgrade the cluster's node pools or…

Flags: `--async`, `--control-plane-soak-duration`, `--image`, `--image-project`, `--image-type`, `--master`
