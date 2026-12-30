# `gcloud container bare-metal admin-clusters`

Create and manage admin clusters in Anthos on bare metal. Back to [index](index.md).

### `create`  ⚠️ write

Create an Anthos on bare metal admin cluster.

```bash
gcloud container bare-metal admin-clusters create ADMIN_CLUSTER (--control-plane-node-configs \| --control-plane-node-configs-from-file) --control-plane-load-balancer-port --control-plane-vip --lvp-node-mounts-config-path --lvp-node-mounts-config-storage-class --lvp-share-path --lvp-share-storage-class --version
gcloud container bare-metal admin-clusters create my-cluster --location=us-west1
```

- `--control-plane-load-balancer-port`: Control plane load balancer port configuration.
- `--control-plane-node-configs`: Control plane node configuration.
- `--control-plane-vip`: VIP for the Kubernetes API of this cluster.
- `--lvp-node-mounts-config-path`: Path for the LVP node mounts class.
- `--lvp-node-mounts-config-storage-class`: Storage class for LVP node mounts.

Flags: `--admin-users`, `--annotations`, `--api-server-args`, `--async`, `--binauthz-evaluation-mode`, `--control-plane-node-labels`, `--control-plane-node-taints`, `--description`, `--enable-application-logs`, `--enable-manual-lb`, `--island-mode-pod-address-cidr-blocks`, `--island-mode-service-address-cidr-blocks`, `--location`, `--login-user`, `--lvp-share-path`, `--lvp-share-storage-class`, `--maintenance-address-cidr-blocks`, `--max-pods-per-node`, `--shared-path-pv-count`, `--uri` (+3 more: `--help`)

### `describe`

Describe an Anthos on bare metal admin cluster.

```bash
gcloud container bare-metal admin-clusters describe ADMIN_CLUSTER
gcloud container bare-metal admin-clusters describe my-cluster --location=us-west1
```

- `--location`: Google Cloud location for the admin_cluster. To set the `location` attribute:…

### `enroll`  ⚠️ write

Enroll an Anthos on bare metal admin cluster.

```bash
gcloud container bare-metal admin-clusters enroll ADMIN_CLUSTER --admin-cluster-membership
gcloud container bare-metal admin-clusters enroll my-cluster --location=us-west1 --admin-cluster-membership=projects/my-project/locations/us-west1/memberships/my-admin-cluster-membership
```

- `--admin-cluster-membership`: ID of the admin_cluster_membership or fully qualified identifier for the…
- `--location`: Google Cloud location for the admin_cluster. To set the `location` attribute:…

Flags: `--admin-cluster-membership-location`, `--async`

### `list`

List Anthos on bare metal admin clusters.

```bash
gcloud container bare-metal admin-clusters list
gcloud container bare-metal admin-clusters list --location=us-west1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `query-version-config`  ⚠️ write

Query versions for creating or upgrading an Anthos on bare metal admin cluster.

```bash
gcloud container bare-metal admin-clusters query-version-config
gcloud container bare-metal admin-clusters query-version-config --location=us-west1
gcloud container bare-metal admin-clusters query-version-config --location=us-west1 --admin-cluster=my-admin-cluster
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--admin-cluster`: ID of the admin_cluster or fully qualified identifier for the admin_cluster.…

### `unenroll`  ⚠️ write

Unenroll an Anthos on bare metal admin cluster so that it is no longer managed by the Anthos On-Prem API.

```bash
gcloud container bare-metal admin-clusters unenroll ADMIN_CLUSTER
gcloud container bare-metal admin-clusters unenroll my-cluster --location=us-west1
```

- `--location`: Google Cloud location for the admin_cluster. To set the `location` attribute:…

Flags: `--allow-missing`, `--async`, `--ignore-errors`, `--validate-only`

### `update`  ⚠️ write

Update an Anthos on bare metal admin cluster.

```bash
gcloud container bare-metal admin-clusters update ADMIN_CLUSTER
gcloud container bare-metal admin-clusters update my-cluster --location=us-west1
```

- `--location`: Google Cloud location for the admin_cluster. To set the `location` attribute:…

Flags: `--api-server-args`, `--async`, `--binauthz-evaluation-mode`, `--control-plane-node-configs`, `--control-plane-node-labels`, `--control-plane-node-taints`, `--description`, `--enable-application-logs`, `--island-mode-service-address-cidr-blocks`, `--login-user`, `--maintenance-address-cidr-blocks`, `--max-pods-per-node`, `--uri`, `--validate-only`, `--version` (+1 more: `--help`)
