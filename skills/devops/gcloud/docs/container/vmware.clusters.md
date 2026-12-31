# `gcloud container vmware clusters`

Create and manage Anthos clusters on VMware. Back to [index](index.md).

### `create`  ⚠️ write

Create an Anthos cluster on VMware.

```bash
gcloud container vmware clusters create CLUSTER --admin-cluster-membership --pod-address-cidr-blocks --service-address-cidr-blocks --control-plane-vip --ingress-vip --version
gcloud container vmware clusters create my-cluster --location=us-west1
```

- `--admin-cluster-membership`: ID of the admin_cluster_membership or fully qualified identifier for the…
- `--control-plane-vip`: VIP for the Kubernetes API of this cluster.
- `--ingress-vip`: VIP for ingress traffic into this cluster.
- `--pod-address-cidr-blocks`: IPv4 address range for all pods in the cluster.
- `--service-address-cidr-blocks`: IPv4 address range for all services in the cluster.

Flags: `--admin-cluster-membership-location`, `--admin-cluster-membership-project`, `--admin-users`, `--annotations`, `--async`, `--control-plane-ip-block`, `--control-plane-node-port`, `--cpus`, `--description`, `--disable-aag-config`, `--disable-control-plane-v2`, `--disable-vsphere-csi`, `--dns-search-domains`, `--dns-servers`, `--enable-advanced-networking`, `--enable-auto-repair`, `--enable-auto-resize`, `--enable-control-plane-v2`, `--enable-dataplane-v2`, `--enable-dhcp` (+23 more: `--help`)

### `delete`  ⚠️ write

Delete an Anthos cluster on VMware.

```bash
gcloud container vmware clusters delete CLUSTER
gcloud container vmware clusters delete my-cluster --location=us-west1
```

- `--location`: Google Cloud location for the cluster. To set the `location` attribute: *…

Flags: `--allow-missing`, `--async`, `--force`, `--ignore-errors`, `--validate-only`

### `describe`

Describe an Anthos cluster on VMware.

```bash
gcloud container vmware clusters describe CLUSTER
gcloud container vmware clusters describe my-cluster --location=us-west1
```

- `--location`: Google Cloud location for the cluster. To set the `location` attribute: *…

### `enroll`  ⚠️ write

Enroll an Anthos cluster on VMware.

```bash
gcloud container vmware clusters enroll CLUSTER --admin-cluster-membership
gcloud container vmware clusters enroll my-cluster --location=us-west1 --admin-cluster-membership=projects/my-project/locations/us-west1/memberships/my-admin-cluster-membership
```

- `--admin-cluster-membership`: ID of the admin_cluster_membership or fully qualified identifier for the…
- `--location`: Google Cloud location for the cluster. To set the `location` attribute: *…

Flags: `--admin-cluster-membership-location`, `--admin-cluster-membership-project`, `--async`, `--local-name`, `--validate-only`

### `list`

List Anthos clusters on VMware.

```bash
gcloud container vmware clusters list
gcloud container vmware clusters list --location=us-west1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `query-version-config`  ⚠️ write

Query versions for creating or upgrading an Anthos on VMware user cluster.

```bash
gcloud container vmware clusters query-version-config
gcloud container vmware clusters query-version-config --location=us-west1
gcloud container vmware clusters query-version-config --location=us-west1 --admin-cluster-membership=my-admin-cluster-membership --admin-cluster-membership-project=my-admin-cluster-project
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--admin-cluster-membership`: ID of the admin_cluster_membership or fully qualified identifier for the…
- `--admin-cluster-membership-project`: Project ID of the Google Cloud project for the admin_cluster_membership. To…

Flags: `--admin-cluster-membership-location`, `--cluster`

### `update`  ⚠️ write

Update an Anthos cluster on VMware.

```bash
gcloud container vmware clusters update CLUSTER
gcloud container vmware clusters update my-cluster --location=us-west1
```

- `--location`: Google Cloud location for the cluster. To set the `location` attribute: *…

Flags: `--admin-users`, `--async`, `--cpus`, `--description`, `--disable-aag-config`, `--disable-auto-repair`, `--disable-auto-resize`, `--disable-vsphere-csi`, `--enable-aag-config`, `--enable-auto-repair`, `--enable-auto-resize`, `--enable-vsphere-csi`, `--memory`, `--metal-lb-config-address-pools`, `--static-ip-config-ip-blocks`, `--upgrade-policy`, `--validate-only`, `--version` (+2 more: `--help`)

### `upgrade`  ⚠️ write

Centrally upgrade an Anthos cluster on VMware.

```bash
gcloud container vmware clusters upgrade CLUSTER --version
gcloud container vmware clusters upgrade my-cluster --location=us-west1 --version=1.13.0-gke.1000
```

- `--version`: Anthos Cluster on VMware version for the cluster resource
- `--location`: Google Cloud location for the cluster. To set the `location` attribute: *…
