# `gcloud container bare-metal clusters`

Create and manage Anthos clusters on bare metal. Back to [index](index.md).

### `create`  ⚠️ write

Create an Anthos cluster on bare metal.

```bash
gcloud container bare-metal clusters create CLUSTER --admin-cluster-membership (--control-plane-node-configs \| --control-plane-node-configs-from-file) --control-plane-load-balancer-port --control-plane-vip --ingress-vip --lvp-node-mounts-config-path --lvp-node-mounts-config-storage-class --lvp-share-path --lvp-share-storage-class --version
gcloud container bare-metal clusters create my-cluster --location=us-west1
```

- `--admin-cluster-membership`: ID of the admin_cluster_membership or fully qualified identifier for the…
- `--control-plane-load-balancer-port`: Control plane load balancer port configuration.
- `--control-plane-node-configs`: Control plane node configuration.
- `--control-plane-vip`: VIP for the Kubernetes API of this cluster.
- `--ingress-vip`: VIP for ingress traffic into this cluster.

Flags: `--admin-cluster-membership-location`, `--admin-cluster-membership-project`, `--admin-users`, `--annotations`, `--api-server-args`, `--async`, `--bgp-address-pools`, `--bgp-asn`, `--bgp-load-balancer-node-configs`, `--bgp-load-balancer-node-labels`, `--bgp-load-balancer-node-taints`, `--bgp-load-balancer-registry-burst`, `--bgp-load-balancer-registry-pull-qps`, `--bgp-peer-configs`, `--binauthz-evaluation-mode`, `--container-runtime`, `--control-plane-node-labels`, `--control-plane-node-taints`, `--control-plane-registry-burst`, `--control-plane-registry-pull-qps` (+30 more: `--help`)

### `delete`  ⚠️ write

Delete an Anthos cluster on bare metal.

```bash
gcloud container bare-metal clusters delete CLUSTER
gcloud container bare-metal clusters delete my-cluster --location=us-west1
```

- `--location`: Google Cloud location for the cluster. To set the `location` attribute: *…

Flags: `--allow-missing`, `--async`, `--force`, `--ignore-errors`, `--validate-only`

### `describe`

Describe an Anthos cluster on bare metal.

```bash
gcloud container bare-metal clusters describe CLUSTER
gcloud container bare-metal clusters describe my-cluster --location=us-west1
```

- `--location`: Google Cloud location for the cluster. To set the `location` attribute: *…

### `enroll`  ⚠️ write

Enroll an Anthos cluster on bare metal.

```bash
gcloud container bare-metal clusters enroll CLUSTER --admin-cluster-membership
gcloud container bare-metal clusters enroll my-cluster --location=us-west1 --admin-cluster-membership=projects/my-project/locations/us-west1/memberships/my-admin-cluster-membership
```

- `--admin-cluster-membership`: ID of the admin_cluster_membership or fully qualified identifier for the…
- `--location`: Google Cloud location for the cluster. To set the `location` attribute: *…

Flags: `--admin-cluster-membership-location`, `--admin-cluster-membership-project`, `--async`

### `list`

List Anthos clusters on bare metal.

```bash
gcloud container bare-metal clusters list
gcloud container bare-metal clusters list --location=us-west1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `query-version-config`  ⚠️ write

Query versions for creating or upgrading an Anthos on bare metal user cluster.

```bash
gcloud container bare-metal clusters query-version-config
gcloud container bare-metal clusters query-version-config --location=us-west1
gcloud container bare-metal clusters query-version-config --location=us-west1 --admin-cluster-membership=my-admin-cluster-membership --admin-cluster-membership-project=my-admin-cluster-project
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--admin-cluster-membership`: ID of the admin_cluster_membership or fully qualified identifier for the…
- `--admin-cluster-membership-project`: Project ID of the Google Cloud project for the admin_cluster_membership. To…

Flags: `--admin-cluster-membership-location`, `--cluster`

### `update`  ⚠️ write

Update an Anthos cluster on bare metal.

```bash
gcloud container bare-metal clusters update CLUSTER
gcloud container bare-metal clusters update my-cluster --location=us-west1
```

- `--location`: Google Cloud location for the cluster. To set the `location` attribute: *…

Flags: `--admin-users`, `--allow-missing`, `--api-server-args`, `--async`, `--bgp-address-pools`, `--bgp-asn`, `--bgp-load-balancer-node-configs`, `--bgp-load-balancer-node-labels`, `--bgp-load-balancer-node-taints`, `--bgp-load-balancer-registry-burst`, `--bgp-load-balancer-registry-pull-qps`, `--bgp-peer-configs`, `--binauthz-evaluation-mode`, `--control-plane-node-configs`, `--control-plane-node-labels`, `--control-plane-node-taints`, `--control-plane-registry-burst`, `--control-plane-registry-pull-qps`, `--description`, `--disable-bgp-load-balancer-serialize-image-pulls` (+21 more: `--help`)
