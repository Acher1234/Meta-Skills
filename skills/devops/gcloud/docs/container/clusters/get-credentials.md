# `gcloud container clusters`

Deploy and teardown Google Kubernetes Engine clusters. Back to [clusters](../clusters.md).

### `get-credentials`

Fetch credentials for a running cluster.

```bash
gcloud container clusters get-credentials NAME
gcloud container clusters get-credentials sample-cluster --location=us-central1-f
```

- `--region`: Compute region (e.g. us-central1) for a regional cluster. Overrides the…
- `--zone`: Compute zone (e.g. us-central1-a) for a zonal cluster. Overrides the default…
- `--location`: Compute zone or region (e.g. us-central1-a or us-central1) for the cluster.…

Flags: `--dns-endpoint`, `--internal-ip`
