# `gcloud container bare-metal node-pools`

Create and manage node pools in an Anthos cluster on bare metal. Back to [index](index.md).

### `create`  ⚠️ write

Create a node pool in an Anthos cluster on bare metal.

```bash
gcloud container bare-metal node-pools create NODE_POOL (--node-configs \| --node-configs-from-file)
gcloud container bare-metal node-pools create my-node-pool --cluster=my-cluster --location=us-west1
```

- `--node-configs`: Bare Metal Node Pool node configuration.
- `--location`: Google Cloud location for the node_pool. To set the `location` attribute: *…
- `--cluster`: cluster of the node_pool. To set the `cluster` attribute: * provide the…

Flags: `--annotations`, `--async`, `--disable-serialize-image-pulls`, `--display-name`, `--node-labels`, `--node-taints`, `--registry-burst`, `--registry-pull-qps`, `--validate-only`

### `delete`  ⚠️ write

Delete a node pool in an Anthos cluster on bare metal.

```bash
gcloud container bare-metal node-pools delete NODE_POOL
gcloud container bare-metal node-pools delete my-node-pool --cluster=my-cluster --location=us-west1
```

- `--location`: Google Cloud location for the node_pool. To set the `location` attribute: *…
- `--cluster`: cluster of the node_pool. To set the `cluster` attribute: * provide the…

Flags: `--allow-missing`, `--async`, `--ignore-errors`, `--validate-only`

### `describe`

Describe a node pool in an Anthos cluster on bare metal.

```bash
gcloud container bare-metal node-pools describe NODE_POOL
gcloud container bare-metal node-pools describe my-node-pool --cluster=my-cluster --location=us-west1
```

- `--location`: Google Cloud location for the node_pool. To set the `location` attribute: *…
- `--cluster`: cluster of the node_pool. To set the `cluster` attribute: * provide the…

### `enroll`  ⚠️ write

Enroll a node pool of a user cluster in Anthos on bare metal.

```bash
gcloud container bare-metal node-pools enroll NODE_POOL
gcloud container bare-metal node-pools enroll my-node-pool --cluster=my-cluster --location=us-west1
```

- `--location`: Google Cloud location for the node_pool. To set the `location` attribute: *…
- `--cluster`: cluster of the node_pool. To set the `cluster` attribute: * provide the…

Flags: `--async`, `--validate-only`

### `list`

List node pools in an Anthos cluster on bare metal.

```bash
gcloud container bare-metal node-pools list --cluster
gcloud container bare-metal node-pools list --cluster=my-cluster --location=us-west1
```

- `--cluster`: ID of the cluster or fully qualified identifier for the cluster. To set the…
- `--location`: Google Cloud location for the cluster. To set the `location` attribute: *…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a node pool in an Anthos cluster on bare metal.

```bash
gcloud container bare-metal node-pools update NODE_POOL
gcloud container bare-metal node-pools update my-node-pool --cluster=my-cluster --location=us-west1
```

- `--location`: Google Cloud location for the node_pool. To set the `location` attribute: *…
- `--cluster`: cluster of the node_pool. To set the `cluster` attribute: * provide the…

Flags: `--allow-missing`, `--async`, `--disable-serialize-image-pulls`, `--display-name`, `--enable-serialize-image-pulls`, `--node-configs`, `--node-labels`, `--node-taints`, `--registry-burst`, `--registry-pull-qps`, `--validate-only`
