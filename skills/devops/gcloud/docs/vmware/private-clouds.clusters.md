# `gcloud vmware private-clouds clusters`

Manage clusters in Google Cloud VMware Engine. Back to [index](index.md).

### `create`  ⚠️ write

Create a Google Cloud VMware Engine cluster.

```bash
gcloud vmware private-clouds clusters create CLUSTER --node-type-config
gcloud vmware private-clouds clusters create my-cluster --location=us-west2-a --project=my-project --private-cloud=my-private-cloud --node-type-config=type=standard-72,count=3
gcloud vmware private-clouds clusters create my-cluster --private-cloud=my-private-cloud --node-type-config=type=standard-72,count=3
```

- `--node-type-config`: Information about the type and number of nodes associated with the cluster.…
- `--location`: Location of the private cloud or cluster. To set the `location` attribute: *…
- `--private-cloud`: VMware Engine private cloud. To set the `private-cloud` attribute: * provide…

Flags: `--async`

### `delete`  ⚠️ write

Delete a Google Cloud VMware Engine cluster.

```bash
gcloud vmware private-clouds clusters delete CLUSTER
gcloud vmware private-clouds clusters delete my-cluster --location=us-west2-a --project=my-project --private-cloud=my-private-cloud
gcloud vmware private-clouds clusters delete my-cluster --private-cloud=my-private-cloud
```

- `--location`: Location of the private cloud or cluster. To set the `location` attribute: *…
- `--private-cloud`: VMware Engine private cloud. To set the `private-cloud` attribute: * provide…

Flags: `--async`

### `describe`

Describe a Google Cloud VMware Engine cluster.

```bash
gcloud vmware private-clouds clusters describe CLUSTER
gcloud vmware private-clouds clusters describe my-cluster --location=us-west2-a --project=my-project --private-cloud=my-private-cloud
gcloud vmware private-clouds clusters describe my-cluster --private-cloud=my-private-cloud
```

- `--location`: Location of the private cloud or cluster. To set the `location` attribute: *…
- `--private-cloud`: VMware Engine private cloud. To set the `private-cloud` attribute: * provide…

### `list`

List clusters in a Google Cloud VMware Engine private cloud.

```bash
gcloud vmware private-clouds clusters list --private-cloud
gcloud vmware private-clouds clusters list --location=us-west2-a --project=my-project --private-cloud=my-private-cloud
gcloud vmware private-clouds clusters list --private-cloud=my-private-cloud
```

- `--private-cloud`: ID of the private cloud or fully qualified identifier for the private cloud.…
- `--location`: Location of the private cloud or cluster. To set the `location` attribute: *…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `mount-datastore`  ⚠️ write

Mount a datastore to a Google Cloud VMware Engine cluster.

```bash
gcloud vmware private-clouds clusters mount-datastore CLUSTER (--datastore-network) --datastore
gcloud vmware private-clouds clusters mount-datastore my-cluster --location=us-west2-a --project=my-project --private-cloud=my-private-cloud --datastore=projects/my-project/locations/us-west2-a/datastores/my-datastore --subnet=my-subnet
gcloud vmware private-clouds clusters mount-datastore my-cluster --private-cloud=my-private-cloud --datastore=projects/my-project/locations/us-west2-a/datastores/my-datastore --subnet=my-subnet
```

- `--datastore-network`: Path to a JSON file containing the datastore network configuration. Use a full…
- `--datastore`: The datastore resource name to mount.
- `--location`: Location of the private cloud or cluster. To set the `location` attribute: *…
- `--private-cloud`: VMware Engine private cloud. To set the `private-cloud` attribute: * provide…
- `--subnet`: Subnet to use for inlined datastore network configuration.

Flags: `--access-mode`, `--async`, `--connection-count`, `--ignore-colocation`, `--mtu`, `--nfs-version`

### `unmount-datastore`  ⚠️ write

Unmount a datastore from a Google Cloud VMware Engine cluster.

```bash
gcloud vmware private-clouds clusters unmount-datastore CLUSTER --datastore
gcloud vmware private-clouds clusters unmount-datastore my-cluster --location=us-west2-a --project=my-project --private-cloud=my-private-cloud --datastore=projects/my-project/locations/us-west2-a/datastores/my-datastore
gcloud vmware private-clouds clusters unmount-datastore my-cluster --private-cloud=my-private-cloud --datastore=projects/my-project/locations/us-west2-a/datastores/my-datastore
```

- `--datastore`: The datastore resource name to unmount.
- `--location`: Location of the private cloud or cluster. To set the `location` attribute: *…
- `--private-cloud`: VMware Engine private cloud. To set the `private-cloud` attribute: * provide…

Flags: `--async`

### `update`  ⚠️ write

Update a Google Cloud VMware Engine cluster.

```bash
gcloud vmware private-clouds clusters update CLUSTER
gcloud vmware private-clouds clusters update my-cluster --location=us-west2-a --project=my-project --private-cloud=my-private-cloud --update-nodes-config=type=standard-72,count=3
gcloud vmware private-clouds clusters update my-cluster --private-cloud=my-private-cloud --update-nodes-config=type=standard-72,count=3
```

- `--location`: Location of the private cloud or cluster. To set the `location` attribute: *…
- `--private-cloud`: VMware Engine private cloud. To set the `private-cloud` attribute: * provide…
- `--update-nodes-config`: Information about the type and number of nodes associated with the cluster.…

Flags: `--async`, `--autoscaling-cool-down-period`, `--autoscaling-max-cluster-node-count`, `--autoscaling-min-cluster-node-count`, `--autoscaling-settings-from-file`, `--node-type-config` (+3 more: `--help`)
