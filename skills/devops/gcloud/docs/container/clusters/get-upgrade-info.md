# `gcloud container clusters`

Deploy and teardown Google Kubernetes Engine clusters. Back to [clusters](../clusters.md).

### `get-upgrade-info`

Get information about upgrades for existing clusters including auto upgrade status, upgrade history, upgrade targets, and end of support timelines.

```bash
gcloud container clusters get-upgrade-info NAME
gcloud container clusters get-upgrade-info sample-cluster
```

- `--location`: Compute zone or region (e.g. us-central1-a or us-central1) for the cluster.…
- `--region`: Compute region (e.g. us-central1) for a regional cluster. Overrides the…
- `--zone`: Compute zone (e.g. us-central1-a) for a zonal cluster. Overrides the default…
