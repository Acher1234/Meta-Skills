# `gcloud bigtable clusters`

Manage Cloud Bigtable clusters. Back to [index](index.md).

### `create`  ⚠️ write

Create a bigtable cluster.

```bash
gcloud bigtable clusters create CLUSTER --zone
gcloud bigtable clusters create my-cluster-id --instance=my-instance-id --zone=us-east1-c
gcloud bigtable clusters create my-cluster-id --instance=my-instance-id --zone=us-east1-c --num-nodes=10
```

- `--zone`: ID of the zone where the cluster is located. Supported zones are listed at…
- `--instance`: Bigtable instance for the cluster. To set the `instance` attribute: * provide…
- `--num-nodes`: Number of nodes to serve.

Flags: `--async`, `--autoscaling-cpu-target`, `--autoscaling-max-nodes`, `--autoscaling-min-nodes`, `--autoscaling-storage-target`, `--kms-key`, `--kms-keyring`, `--kms-location`, `--kms-project`, `--node-scaling-factor`

### `delete`  ⚠️ write

Delete a bigtable cluster.

```bash
gcloud bigtable clusters delete CLUSTER
gcloud bigtable clusters delete my-cluster-id --instance=my-instance-id
```

- `--instance`: Bigtable instance for the cluster. To set the `instance` attribute: * provide…

### `describe`

Describe an existing Bigtable cluster.

```bash
gcloud bigtable clusters describe CLUSTER
gcloud bigtable clusters describe my-cluster-id --instance=my-instance-id
```

- `--instance`: Bigtable instance for the cluster. To set the `instance` attribute: * provide…

### `list`

List existing Bigtable clusters.

```bash
gcloud bigtable clusters list
gcloud bigtable clusters list --instances=my-instance-id
gcloud bigtable clusters list --instances=my-instance-id,my-other-instance-id
```

- `--instances`: IDs of the instances or fully qualified identifiers for the instances. To set…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a Bigtable cluster's number of nodes.

```bash
gcloud bigtable clusters update CLUSTER
gcloud bigtable clusters update my-cluster-id --instance=my-instance-id --num-nodes=10
```

- `--instance`: Bigtable instance for the cluster. To set the `instance` attribute: * provide…
- `--num-nodes`: Number of nodes to serve.

Flags: `--async`, `--autoscaling-cpu-target`, `--autoscaling-max-nodes`, `--autoscaling-min-nodes`, `--autoscaling-storage-target`, `--disable-autoscaling`
