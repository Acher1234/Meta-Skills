# `gcloud container vmware node-pools`

Create and manage node pools in an Anthos cluster on VMware. Back to [index](index.md).

### `create`  ⚠️ write

Create a node pool in an Anthos cluster on VMware.

```bash
gcloud container vmware node-pools create NODE_POOL --image-type
gcloud container vmware node-pools create my-node-pool --cluster=my-cluster --location=us-west1
```

- `--image-type`: OS image type to use on node pool instances.
- `--location`: Google Cloud location for the node_pool. To set the `location` attribute: *…
- `--cluster`: cluster of the node_pool. To set the `cluster` attribute: * provide the…

Flags: `--annotations`, `--async`, `--boot-disk-size`, `--cpus`, `--display-name`, `--enable-load-balancer`, `--image`, `--max-replicas`, `--memory`, `--min-replicas`, `--node-labels`, `--node-taints`, `--replicas`, `--validate-only`

### `delete`  ⚠️ write

Delete a node pool in an Anthos cluster on VMware.

```bash
gcloud container vmware node-pools delete NODE_POOL
gcloud container vmware node-pools delete my-node-pool --cluster=my-cluster --location=us-west1
```

- `--location`: Google Cloud location for the node_pool. To set the `location` attribute: *…
- `--cluster`: cluster of the node_pool. To set the `cluster` attribute: * provide the…

Flags: `--allow-missing`, `--async`, `--ignore-errors`, `--validate-only`

### `describe`

Describe a node pool in an Anthos cluster on VMware.

```bash
gcloud container vmware node-pools describe NODE_POOL
gcloud container vmware node-pools describe my-node-pool --cluster=my-cluster --location=us-west1
```

- `--location`: Google Cloud location for the node_pool. To set the `location` attribute: *…
- `--cluster`: cluster of the node_pool. To set the `cluster` attribute: * provide the…

### `enroll`  ⚠️ write

Enroll a node pool in an Anthos cluster on VMware.

```bash
gcloud container vmware node-pools enroll NODE_POOL
gcloud container vmware node-pools enroll my-node-pool --cluster=my-cluster --location=us-west1
```

- `--location`: Google Cloud location for the node_pool. To set the `location` attribute: *…
- `--cluster`: cluster of the node_pool. To set the `cluster` attribute: * provide the…

Flags: `--async`

### `list`

List node pools in an Anthos cluster on VMware.

```bash
gcloud container vmware node-pools list --cluster
gcloud container vmware node-pools list --cluster=my-cluster --location=us-west1
```

- `--cluster`: ID of the cluster or fully qualified identifier for the cluster. To set the…
- `--location`: Google Cloud location for the cluster. To set the `location` attribute: *…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a node pool in an Anthos cluster on VMware.

```bash
gcloud container vmware node-pools update NODE_POOL
gcloud container vmware node-pools update my-node-pool --cluster=my-cluster --location=us-west1
```

- `--location`: Google Cloud location for the node_pool. To set the `location` attribute: *…
- `--cluster`: cluster of the node_pool. To set the `cluster` attribute: * provide the…

Flags: `--async`, `--boot-disk-size`, `--cpus`, `--disable-load-balancer`, `--display-name`, `--enable-load-balancer`, `--image`, `--image-type`, `--max-replicas`, `--memory`, `--min-replicas`, `--node-labels`, `--node-taints`, `--replicas`, `--validate-only`
