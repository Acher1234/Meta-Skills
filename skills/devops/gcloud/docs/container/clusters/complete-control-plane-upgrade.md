# `gcloud container clusters`

Deploy and teardown Google Kubernetes Engine clusters. Back to [clusters](../clusters.md).

### `complete-control-plane-upgrade`  ⚠️ write

Complete the control plane upgrade for an existing cluster.

```bash
gcloud container clusters complete-control-plane-upgrade NAME
gcloud container clusters complete-control-plane-upgrade sample-cluster
```

- `--location`: Compute zone or region (e.g. us-central1-a or us-central1) for the cluster.…
- `--region`: Compute region (e.g. us-central1) for a regional cluster. Overrides the…
- `--zone`: Compute zone (e.g. us-central1-a) for a zonal cluster. Overrides the default…
