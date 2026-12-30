# `gcloud vmware private-clouds`

Manage private clouds in Google Cloud VMware Engine. Back to [index](index.md).

### `create`  ⚠️ write

Create a VMware Engine private cloud.

```bash
gcloud vmware private-clouds create PRIVATE_CLOUD --cluster --management-range --node-type-config --vmware-engine-network
gcloud vmware private-clouds create my-private-cloud --location=us-west2-a --project=my-project --cluster=my-management-cluster --node-type-config=type=standard-72,count=3 --management-range=192.168.0.0/24 --vmware-engine-network=my-network
gcloud vmware private-clouds create my-private-cloud --cluster=my-management-cluster --node-type-config=type=standard-72,count=3 --management-range=192.168.0.0/24 --vmware-engine-network=my-network
```

- `--cluster`: ID of the cluster or fully qualified identifier for the cluster. To set the…
- `--node-type-config`: Information about the type and number of nodes associated with the cluster.…
- `--management-range`: IP address range in the private cloud to use for management appliances, in…
- `--vmware-engine-network`: Resource ID of the VMware Engine network attached to the private cloud.
- `--location`: Location of the private cloud or cluster. To set the `location` attribute: *…

Flags: `--async`, `--description`, `--kms-key`, `--preferred-zone`, `--secondary-zone`, `--type`

### `delete`  ⚠️ write

Delete a Google Cloud VMware Engine private cloud.

```bash
gcloud vmware private-clouds delete PRIVATE_CLOUD
gcloud vmware private-clouds delete my-private-cloud --location=us-west2-a --project=my-project
gcloud vmware private-clouds delete my-private-cloud
```

- `--location`: Location of the private cloud or cluster. To set the `location` attribute: *…

Flags: `--async`, `--delay-hours`

### `delete-now`  ⚠️ write

Permanent deletion of a Google Cloud VMware Engine private cloud currently in soft-deleted state.

```bash
gcloud vmware private-clouds delete-now PRIVATE_CLOUD
gcloud vmware private-clouds delete-now my-private-cloud --location=us-west2-a --project=my-project
gcloud vmware private-clouds delete-now my-private-cloud
```

- `--location`: Location of the private cloud or cluster. To set the `location` attribute: *…

Flags: `--async`

### `describe`

Describe a Google Cloud VMware Engine private cloud.

```bash
gcloud vmware private-clouds describe PRIVATE_CLOUD
gcloud vmware private-clouds describe my-private-cloud --location=us-west2-a --project=my-project
gcloud vmware private-clouds describe my-private-cloud
```

- `--location`: Location of the private cloud or cluster. To set the `location` attribute: *…

### `list`

List Google Cloud VMware Engine private clouds.

```bash
gcloud vmware private-clouds list
gcloud vmware private-clouds list --location=us-west2-a
gcloud vmware private-clouds list
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `migrate-management-vms`  ⚠️ write

Migrate the management VMs of a private cloud to a workload cluster.

```bash
gcloud vmware private-clouds migrate-management-vms PRIVATE_CLOUD --cluster
gcloud vmware private-clouds migrate-management-vms my-private-cloud --cluster=my-cluster --location=us-west1-a --project=my-project
gcloud vmware private-clouds migrate-management-vms my-private-cloud --cluster=my-cluster
```

- `--cluster`: The ID of the cluster to migrate the management VMs to.
- `--location`: Location of the private cloud or cluster. To set the `location` attribute: *…

Flags: `--async`

### `undelete`  ⚠️ write

Cancel deletion of a Google Cloud VMware Engine private cloud.

```bash
gcloud vmware private-clouds undelete PRIVATE_CLOUD
gcloud vmware private-clouds undelete my-private-cloud --location=us-west2-a --project=my-project
gcloud vmware private-clouds undelete my-private-cloud
```

- `--location`: Location of the private cloud or cluster. To set the `location` attribute: *…

Flags: `--async`

### `update`  ⚠️ write

Update a Google Cloud VMware Engine private cloud.

```bash
gcloud vmware private-clouds update PRIVATE_CLOUD
gcloud vmware private-clouds update my-private-cloud --location=us-west2-a --project=my-project --description='Example description'
gcloud vmware private-clouds update my-private-cloud --description='Example description'
```

- `--location`: Location of the private cloud or cluster. To set the `location` attribute: *…
- `--description`: Text describing the private cloud

Flags: `--async`, `--encryption-type`, `--kms-key`
