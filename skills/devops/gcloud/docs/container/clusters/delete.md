# `gcloud container clusters`

Deploy and teardown Google Kubernetes Engine clusters. Back to [clusters](../clusters.md).

### `delete`  ⚠️ write

Delete an existing cluster for running containers.

```bash
gcloud container clusters delete NAME …
gcloud container clusters delete sample-cluster
```

- `--location`: Compute zone or region (e.g. us-central1-a or us-central1) for the cluster.…
- `--region`: Compute region (e.g. us-central1) for a regional cluster. Overrides the…
- `--zone`: Compute zone (e.g. us-central1-a) for a zonal cluster. Overrides the default…

Flags: `--async`
