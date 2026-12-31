# `gcloud oracle-database cloud-vm-clusters`

Manage Cloud Vm Cluster resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a new CloudVmCluster.

```bash
gcloud oracle-database cloud-vm-clusters create CLOUD_VM_CLUSTER --exadata-infrastructure
gcloud oracle-database cloud-vm-clusters create my-instance --location=us-east4 --display-name="my instance" \
gcloud oracle-database cloud-vm-clusters create my-instance --location=us-east4 --display-name="my instance" \
```

- `--exadata-infrastructure`: ID of the cloudExadataInfrastructure or fully qualified identifier for the…
- `--location`: For resources [backup-odb-subnet, cloud_vm_cluster, exadata-infrastructure,…
- `--display-name`: User friendly name for this resource.

Flags: `--async`, `--backup-odb-subnet`, `--backup-subnet-cidr`, `--cidr`, `--diagnostics-data-collection-options-events-enabled`, `--diagnostics-data-collection-options-health-monitoring-enabled`, `--diagnostics-data-collection-options-incident-logs-enabled`, `--exascale-db-storage-vault`, `--identity-connector-disabled`, `--labels`, `--network`, `--odb-dns-zone`, `--odb-network`, `--odb-subnet`, `--properties-cluster-name`, `--properties-cpu-core-count`, `--properties-data-storage-size-tb`, `--properties-db-node-storage-size-gb`, `--properties-db-server-ocids`, `--properties-disk-redundancy` (+17 more: `--help`)

### `delete`  ⚠️ write

Delete a CloudVmCluster.

```bash
gcloud oracle-database cloud-vm-clusters delete CLOUD_VM_CLUSTER
gcloud oracle-database cloud-vm-clusters delete my-instance --location=us-east4
```

- `--location`: The location id of the cloudVmCluster resource. To set the `location`…

Flags: `--async`, `--force`, `--request-id`

### `describe`

Describe cloudVmClusters.

```bash
gcloud oracle-database cloud-vm-clusters describe CLOUD_VM_CLUSTER
gcloud oracle-database cloud-vm-clusters describe
```

- `--location`: The location id of the cloudVmCluster resource. To set the `location`…

### `disable-identity-connector`  ⚠️ write

Disable the Workload Identity Connector for a Cloud VM Cluster.

```bash
gcloud oracle-database cloud-vm-clusters disable-identity-connector CLOUD_VM_CLUSTER
gcloud oracle-database cloud-vm-clusters disable-identity-connector my-cluster --location=us-east4
```

- `--location`: The location id of the cloudVmCluster resource. To set the `location`…

Flags: `--async`

### `enable-identity-connector`  ⚠️ write

Enable the Workload Identity Connector for a Cloud VM Cluster.

```bash
gcloud oracle-database cloud-vm-clusters enable-identity-connector CLOUD_VM_CLUSTER
gcloud oracle-database cloud-vm-clusters enable-identity-connector my-cluster --location=us-east4
```

- `--location`: The location id of the cloudVmCluster resource. To set the `location`…

Flags: `--async`

### `list`

List all CloudVmClusters.

```bash
gcloud oracle-database cloud-vm-clusters list --location
gcloud oracle-database cloud-vm-clusters list --location=us-east4
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update labels of a CloudVmCluster.

```bash
gcloud oracle-database cloud-vm-clusters update CLOUD_VM_CLUSTER
gcloud oracle-database cloud-vm-clusters update my-instance --location=us-east4 --update-labels=env=prod,team=oasis
gcloud oracle-database cloud-vm-clusters update my-instance --location=us-east4 --remove-labels=team
```

- `--location`: The location id of the cloudVmCluster resource. To set the `location`…
- `--update-labels`: Update labels value or add key value pair. Labels or tags associated with the…
- `--remove-labels`: Remove existing value from map labels. Sets `remove_labels` value. :::…

Flags: `--async`, `--labels`, `--request-id` (+1 more: `--help`)
