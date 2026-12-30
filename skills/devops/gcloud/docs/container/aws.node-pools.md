# `gcloud container aws node-pools`

*(DEPRECATED)* Create and manage node pools in an Anthos cluster on AWS. Back to [index](index.md).

### `create`  ⚠️ write

*(DEPRECATED)* Create a node pool in an Anthos cluster on AWS.

```bash
gcloud container aws node-pools create NODE_POOL --config-encryption-kms-key-arn --iam-instance-profile --max-nodes --min-nodes --max-pods-per-node --node-version --subnet-id
gcloud container aws node-pools create my-node-pool --cluster=my-cluster --location=us-west1 --iam-instance-profile=IAM_INSTANCE_PROFILE --node-version=NODE_VERSION --subnet-id=SUBNET_ID
```

- `--config-encryption-kms-key-arn`: Amazon Resource Name (ARN) of the AWS KMS key to encrypt the user data.
- `--max-nodes`: Maximum number of nodes in the node pool.
- `--max-pods-per-node`: Maximum number of pods per node.
- `--min-nodes`: Minimum number of nodes in the node pool.
- `--iam-instance-profile`: Name or ARN of the IAM instance profile associated with the node pool.

Flags: `--annotations`, `--async`, `--autoscaling-metrics`, `--autoscaling-metrics-granularity`, `--cluster`, `--enable-autorepair`, `--instance-type`, `--kubelet-config-cpu-cfs-quota`, `--kubelet-config-cpu-cfs-quota-period`, `--kubelet-config-cpu-manager-policy`, `--kubelet-config-pod-pids-limit`, `--location`, `--max-surge-update`, `--max-unavailable-update`, `--node-labels`, `--node-taints`, `--node-version`, `--proxy-secret-arn`, `--proxy-secret-version-id`, `--root-volume-iops` (+10 more: `--help`)

### `delete`  ⚠️ write

*(DEPRECATED)* Delete a node pool in an Anthos cluster on AWS.

```bash
gcloud container aws node-pools delete NODE_POOL
gcloud container aws node-pools delete my-node-pool --cluster=my-cluster --location=us-west1
```

- `--location`: Google Cloud location for the node_pool. To set the `location` attribute: *…
- `--cluster`: cluster of the node_pool. To set the `cluster` attribute: * provide the…

Flags: `--allow-missing`, `--async`, `--ignore-errors`, `--validate-only`

### `describe`

*(DEPRECATED)* Describe a node pool in an Anthos cluster on AWS.

```bash
gcloud container aws node-pools describe NODE_POOL
gcloud container aws node-pools describe my-node-pool --cluster=my-cluster --location=us-west1
```

- `--location`: Google Cloud location for the node_pool. To set the `location` attribute: *…
- `--cluster`: cluster of the node_pool. To set the `cluster` attribute: * provide the…

### `list`

*(DEPRECATED)* List node pools in an Anthos cluster on AWS.

```bash
gcloud container aws node-pools list --cluster
gcloud container aws node-pools list --cluster=my-cluster --location=us-west1
```

- `--cluster`: ID of the cluster or fully qualified identifier for the cluster. To set the…
- `--location`: Google Cloud location for the cluster. To set the `location` attribute: *…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `rollback`  ⚠️ write

*(DEPRECATED)* Rollback a node pool in an Anthos cluster on AWS.

```bash
gcloud container aws node-pools rollback NODE_POOL
gcloud container aws node-pools rollback my-node-pool --cluster=my-cluster --location=us-west1
```

- `--location`: Google Cloud location for the node_pool. To set the `location` attribute: *…
- `--cluster`: cluster of the node_pool. To set the `cluster` attribute: * provide the…

Flags: `--async`, `--respect-pdb`

### `update`  ⚠️ write

*(DEPRECATED)* Update a node pool in an Anthos cluster on AWS.

```bash
gcloud container aws node-pools update NODE_POOL
gcloud container aws node-pools update my-node-pool --cluster=my-cluster --location=us-west1 --node-version=NODE_VERSION
```

- `--location`: Google Cloud location for the node_pool. To set the `location` attribute: *…
- `--cluster`: cluster of the node_pool. To set the `cluster` attribute: * provide the…
- `--node-version`: Kubernetes version to use for the node pool.

Flags: `--annotations`, `--async`, `--autoscaling-metrics`, `--autoscaling-metrics-granularity`, `--config-encryption-kms-key-arn`, `--enable-autorepair`, `--iam-instance-profile`, `--instance-type`, `--max-nodes`, `--max-surge-update`, `--max-unavailable-update`, `--min-nodes`, `--node-labels`, `--proxy-secret-arn`, `--proxy-secret-version-id`, `--root-volume-iops`, `--root-volume-kms-key-arn`, `--root-volume-size`, `--root-volume-throughput`, `--root-volume-type` (+11 more: `--help`)
