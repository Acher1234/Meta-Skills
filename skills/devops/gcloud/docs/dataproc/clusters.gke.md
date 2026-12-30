# `gcloud dataproc clusters gke`

Create Dataproc GKE-based virtual clusters. Back to [index](index.md).

### `create`  ⚠️ write

Create a GKE-based virtual cluster.

```bash
gcloud dataproc clusters gke create CLUSTER --gke-cluster --spark-engine-version
gcloud dataproc clusters gke create my-cluster --region=us-central1 --gke-cluster=my-gke-cluster --spark-engine-version=latest --pools='name=dp,roles=default'
gcloud dataproc clusters gke create my-cluster --region=us-central1 --gke-cluster=my-gke-cluster --gke-cluster-location=us-central1-f --spark-engine-version=3.1 --pools='name=dp,roles=default'
```

- `--gke-cluster`: ID of the gke-cluster or fully qualified identifier for the gke-cluster. To…
- `--spark-engine-version`: The version of the Spark engine to run on this cluster.
- `--region`: Dataproc region for the cluster. Each Dataproc region constitutes an…
- `--pools`: Each `--pools` flag represents a GKE node pool associated with the virtual…
- `--gke-cluster-location`: GKE region for the gke-cluster. To set the `gke-cluster-location` attribute: *…

Flags: `--async`, `--history-server-cluster`, `--history-server-cluster-region`, `--metastore-service`, `--metastore-service-location`, `--namespace`, `--properties`, `--setup-workload-identity`, `--staging-bucket`
