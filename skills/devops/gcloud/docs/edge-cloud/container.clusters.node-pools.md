# `gcloud edge-cloud container clusters node-pools`

Manage Kubernetes Edge node pools. Back to [index](index.md).

### `create`  ⚠️ write

Create an Edge Container node pool.

```bash
gcloud edge-cloud container clusters node-pools create NODE_POOL --node-count --node-location
gcloud edge-cloud container clusters node-pools create my-nodePool --cluster=<my-cluster> --location=us-central1 --node-location=<my-node-location> --node-count=3
gcloud edge-cloud container clusters node-pools create my-nodePool --cluster=<my-cluster> --location=us-central1 --node-location=<my-node-location> --node-count=3 --machine-filter="name:<name>"
```

- `--node-location`: Google Edge Cloud zone where nodes in this node pool will be created.
- `--node-count`: Default nodeCount used by this node pool.
- `--location`: Google Cloud location for the node pool. To set the `location` attribute: *…
- `--cluster`: Cluster of the node pool. To set the `cluster` attribute: * provide the…
- `--machine-filter`: Only machines matching this filter will be allowed to join the node pool. The…

Flags: `--async`, `--labels`, `--local-disk-kms-key`, `--lro-timeout`, `--node-labels`, `--node-storage-schema`

### `delete`  ⚠️ write

Delete an Edge Container nodePool.

```bash
gcloud edge-cloud container clusters node-pools delete NODE_POOL
gcloud edge-cloud container clusters node-pools delete my-nodePool --cluster=<my-cluster> --location=us-central1
```

- `--location`: The global location name. To set the `location` attribute: * provide the…
- `--cluster`: Kubernetes cluster. To set the `cluster` attribute: * provide the argument…

Flags: `--async`

### `describe`

Show details about the nodePool.

```bash
gcloud edge-cloud container clusters node-pools describe NODE_POOL
gcloud edge-cloud container clusters node-pools describe my-nodePool --location=us-central1 --cluster=<my-cluster>
```

- `--location`: The global location name. To set the `location` attribute: * provide the…
- `--cluster`: Kubernetes cluster. To set the `cluster` attribute: * provide the argument…

### `list`

List Edge Container nodePools.

```bash
gcloud edge-cloud container clusters node-pools list
gcloud edge-cloud container clusters node-pools list --location=us-central1 --cluster=<my-cluster>
```

- `--location`: The global location name. To set the `location` attribute: * provide the…
- `--cluster`: ID of the cluster or fully qualified identifier for the cluster. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Updates an Edge Container node pool.

```bash
gcloud edge-cloud container clusters node-pools update NODE_POOL
gcloud edge-cloud container clusters node-pools update my-node-pool --location=us-central1 --cluster=<my-cluster>       --node-count=<new-count>
```

- `--location`: Google Cloud location for the node pool. To set the `location` attribute: *…
- `--cluster`: Cluster of the node pool. To set the `cluster` attribute: * provide the…
- `--node-count`: Default nodeCount used by this node pool.

Flags: `--async`, `--local-disk-kms-key`, `--lro-timeout`, `--machine-filter`, `--node-labels`, `--use-google-managed-key` (+3 more: `--help`)
