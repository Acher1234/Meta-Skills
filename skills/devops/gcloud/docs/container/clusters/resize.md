# `gcloud container clusters`

Deploy and teardown Google Kubernetes Engine clusters. Back to [clusters](../clusters.md).

### `resize`  ⚠️ write

Resizes an existing cluster for running containers.

```bash
gcloud container clusters resize NAME (--num-nodes \| --size)
gcloud container clusters resize sample-cluster --num-nodes=2
```

- `--size`: (DEPRECATED) Target number of nodes in the cluster. The --size flag is now…
- `--num-nodes`: Target number of nodes in the cluster.
- `--location`: Compute zone or region (e.g. us-central1-a or us-central1) for the cluster.…
- `--region`: Compute region (e.g. us-central1) for a regional cluster. Overrides the…
- `--zone`: Compute zone (e.g. us-central1-a) for a zonal cluster. Overrides the default…

Flags: `--async`, `--node-pool`
