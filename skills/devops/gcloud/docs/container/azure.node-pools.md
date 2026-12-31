# `gcloud container azure node-pools`

*(DEPRECATED)* Create and manage node pools in an Anthos cluster on Azure. Back to [index](index.md).

### `create`  ⚠️ write

*(DEPRECATED)* Create a node pool in an Anthos cluster on Azure.

```bash
gcloud container azure node-pools create NODE_POOL --max-nodes --min-nodes --max-pods-per-node --node-version --ssh-public-key --subnet-id
gcloud container azure node-pools create my-node-pool --cluster=my-cluster --location=us-west1 --node-version=NODE_VERSION --ssh-public-key=SSH_PUBLIC_KEY --subnet-id=SUBNET_ID
```

- `--max-nodes`: Maximum number of nodes in the node pool.
- `--max-pods-per-node`: Maximum number of pods per node.
- `--min-nodes`: Minimum number of nodes in the node pool.
- `--node-version`: Kubernetes version to use for the node pool.
- `--ssh-public-key`: SSH public key to use for authentication.

Flags: `--annotations`, `--async`, `--azure-availability-zone`, `--cluster`, `--config-encryption-key-id`, `--config-encryption-public-key`, `--enable-autorepair`, `--location`, `--node-labels`, `--node-taints`, `--proxy-resource-group-id`, `--proxy-secret-id`, `--root-volume-size`, `--subnet-id`, `--tags`, `--validate-only`, `--vm-size`

### `delete`  ⚠️ write

*(DEPRECATED)* Delete a node pool in an Anthos cluster on Azure.

```bash
gcloud container azure node-pools delete NODE_POOL
gcloud container azure node-pools delete my-node-pool --cluster=my-cluster --location=us-west1
```

- `--location`: Google Cloud location for the nodepool. To set the `location` attribute: *…
- `--cluster`: cluster of the nodepool. To set the `cluster` attribute: * provide the…

Flags: `--allow-missing`, `--async`, `--ignore-errors`

### `describe`

*(DEPRECATED)* Describe a node pool in an Anthos cluster on Azure.

```bash
gcloud container azure node-pools describe NODE_POOL
gcloud container azure node-pools describe my-node-pool --cluster=my-cluster --location=us-west1
```

- `--location`: Google Cloud location for the nodepool. To set the `location` attribute: *…
- `--cluster`: cluster of the nodepool. To set the `cluster` attribute: * provide the…

### `list`

*(DEPRECATED)* List node pools in an Anthos cluster on Azure.

```bash
gcloud container azure node-pools list --cluster
gcloud container azure node-pools list --cluster=my-cluster --location=us-west1
```

- `--cluster`: ID of the cluster or fully qualified identifier for the cluster. To set the…
- `--location`: Google Cloud location for the cluster. To set the `location` attribute: *…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

*(DEPRECATED)* Update a node pool in an Anthos cluster on Azure.

```bash
gcloud container azure node-pools update NODE_POOL
gcloud container azure node-pools update my-node-pool --cluster=my-cluster --location=us-west1 --node-version=NODE_VERSION
```

- `--location`: Google Cloud location for the nodepool. To set the `location` attribute: *…
- `--cluster`: cluster of the nodepool. To set the `cluster` attribute: * provide the…
- `--node-version`: Kubernetes version to use for the node pool.

Flags: `--annotations`, `--async`, `--enable-autorepair`, `--max-nodes`, `--min-nodes`, `--ssh-public-key`, `--validate-only` (+1 more: `--help`)
