# `gcloud container node-pools`

Create and delete operations for Google Kubernetes Engine node pools. Back to [index](index.md).

### `complete-upgrade`  ⚠️ write

Complete a node pool upgrade.

```bash
gcloud container node-pools complete-upgrade NAME
gcloud container node-pools complete-upgrade node-pool-1 --cluster=sample-cluster
```

- `--location`: Compute zone or region (e.g. us-central1-a or us-central1) for the cluster.…
- `--region`: Compute region (e.g. us-central1) for a regional cluster. Overrides the…
- `--zone`: Compute zone (e.g. us-central1-a) for a zonal cluster. Overrides the default…
- `--cluster`: Cluster to which the node pool belongs. Overrides the default…

### `create`  ⚠️ write

Create a node pool in a running cluster.

```bash
gcloud container node-pools create NAME
gcloud container node-pools create node-pool-1 --cluster=sample-cluster
gcloud container node-pools create node-pool-1 --cluster=sample-cluster --num-nodes=5
```

- `--location`: Compute zone or region (e.g. us-central1-a or us-central1) for the cluster.…
- `--region`: Compute region (e.g. us-central1) for a regional cluster. Overrides the…
- `--zone`: Compute zone (e.g. us-central1-a) for a zonal cluster. Overrides the default…
- `--cluster`: The cluster to add the node pool to. Overrides the default *container/cluster*…
- `--num-nodes`: The number of nodes in the node pool in each of the cluster's zones. Defaults…

Flags: `--accelerator`, `--accelerator-network-profile`, `--additional-node-network`, `--additional-pod-network`, `--async`, `--autoscaled-rollout-policy`, `--boot-disk-kms-key`, `--boot-disk-provisioned-iops`, `--boot-disk-provisioned-throughput`, `--confidential-node-type`, `--consolidation-delay`, `--containerd-config-from-file`, `--create-pod-ipv4-range`, `--data-cache-count`, `--disk-size`, `--disk-type`, `--enable-autoprovisioning`, `--enable-autorepair`, `--enable-autoscaling`, `--enable-autoupgrade` (+74 more: `--help`)

### `delete`  ⚠️ write

Delete an existing node pool in a running cluster.

```bash
gcloud container node-pools delete NAME
gcloud container node-pools delete node-pool-1 --cluster=sample-cluster
```

- `--location`: Compute zone or region (e.g. us-central1-a or us-central1) for the cluster.…
- `--region`: Compute region (e.g. us-central1) for a regional cluster. Overrides the…
- `--zone`: Compute zone (e.g. us-central1-a) for a zonal cluster. Overrides the default…
- `--cluster`: The cluster from which to delete the node pool. Overrides the default…

Flags: `--async`

### `describe`

Describe an existing node pool for a cluster.

```bash
gcloud container node-pools describe NAME
gcloud container node-pools describe node-pool-1 --cluster=sample-cluster
```

- `--location`: Compute zone or region (e.g. us-central1-a or us-central1) for the cluster.…
- `--region`: Compute region (e.g. us-central1) for a regional cluster. Overrides the…
- `--zone`: Compute zone (e.g. us-central1-a) for a zonal cluster. Overrides the default…
- `--cluster`: The name of the cluster. Overrides the default *container/cluster* property…

### `get-upgrade-info`

Get upgrade information for an existing node pool for a cluster.

```bash
gcloud container node-pools get-upgrade-info NAME
gcloud container node-pools get-upgrade-info node-pool-1 --cluster=sample-cluster
```

- `--location`: Compute zone or region (e.g. us-central1-a or us-central1) for the cluster.…
- `--region`: Compute region (e.g. us-central1) for a regional cluster. Overrides the…
- `--zone`: Compute zone (e.g. us-central1-a) for a zonal cluster. Overrides the default…
- `--cluster`: The name of the cluster. Overrides the default *container/cluster* property…

### `list`

List existing node pools for a cluster.

```bash
gcloud container node-pools list
gcloud container node-pools list --cluster=sample-cluster
```

- `--location`: Compute zone or region (e.g. us-central1-a or us-central1) for the cluster.…
- `--region`: Compute region (e.g. us-central1) for a regional cluster. Overrides the…
- `--zone`: Compute zone (e.g. us-central1-a) for a zonal cluster. Overrides the default…
- `--cluster`: The name of the cluster. Overrides the default *container/cluster* property…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `rollback`  ⚠️ write

Rollback a node-pool upgrade.

```bash
gcloud container node-pools rollback NAME
gcloud container node-pools rollback node-pool-1 --cluster=sample-cluster
```

- `--location`: Compute zone or region (e.g. us-central1-a or us-central1) for the cluster.…
- `--region`: Compute region (e.g. us-central1) for a regional cluster. Overrides the…
- `--zone`: Compute zone (e.g. us-central1-a) for a zonal cluster. Overrides the default…
- `--cluster`: The cluster from which to rollback the node pool. Overrides the default…

Flags: `--async`, `--respect-pdb`

### `update`  ⚠️ write

Updates a node pool in a running cluster.

```bash
gcloud container node-pools update NAME (--accelerator \| --confidential-node-type \| --consolidation-delay \| --containerd-config-from-file \| …)
gcloud container node-pools update node-pool-1 --cluster=sample-cluster --enable-autoupgrade
```

- `--accelerator`: Attaches accelerators (e.g. GPUs) to all nodes. *type*::: (Required) The…
- `--confidential-node-type`: Recreate all the nodes in the node pool to be confidential VM…
- `--consolidation-delay`: Set the duration after which the Cluster Autoscaler can scale down…
- `--containerd-config-from-file`: Path of the YAML file that contains containerd configuration entries like…
- `--location`: Compute zone or region (e.g. us-central1-a or us-central1) for the cluster.…

Flags: `--async`, `--autoscaled-rollout-policy`, `--boot-disk-provisioned-iops`, `--boot-disk-provisioned-throughput`, `--cluster`, `--datapath-provider`, `--disk-size`, `--disk-type`, `--enable-autoprovisioning`, `--enable-autorepair`, `--enable-autoscaling`, `--enable-autoupgrade`, `--enable-blue-green-upgrade`, `--enable-confidential-nodes`, `--enable-gvnic`, `--enable-image-streaming`, `--enable-insecure-kubelet-readonly-port`, `--enable-kernel-module-signature-enforcement`, `--enable-private-nodes`, `--enable-queued-provisioning` (+34 more: `--help`)
