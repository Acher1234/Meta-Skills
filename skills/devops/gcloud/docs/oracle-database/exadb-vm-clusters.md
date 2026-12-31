# `gcloud oracle-database exadb-vm-clusters`

Manage Exadb Vm Cluster resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a new ExadbVmCluster.

```bash
gcloud oracle-database exadb-vm-clusters create EXADB_VM_CLUSTER --backup-odb-subnet --properties-enabled-ecpu-count-per-node --properties-exascale-db-storage-vault --properties-grid-image-id --properties-hostname-prefix --properties-node-count --properties-shape-attribute --properties-ssh-public-keys --vm-file-system-storage-size-in-gbs-per-node --display-name --odb-subnet
gcloud oracle-database exadb-vm-clusters create my-instance --location=us-east4 --display-name="my instance" \
```

- `--backup-odb-subnet`: ID of the odbSubnet or fully qualified identifier for the odbSubnet. To set…
- `--odb-subnet`: ID of the odbSubnet or fully qualified identifier for the odbSubnet. To set…
- `--properties-enabled-ecpu-count-per-node`: The number of ECPUs enabled per node for an exadata vm cluster on exascale…
- `--properties-exascale-db-storage-vault`: ID of the exascaleDbStorageVault or fully qualified identifier for the…
- `--properties-grid-image-id`: Grid Infrastructure Version.

Flags: `--async`, `--data-collection-options-is-diagnostics-events-enabled`, `--data-collection-options-is-health-monitoring-enabled`, `--data-collection-options-is-incident-logs-enabled`, `--display-name`, `--identity-connector-disabled`, `--labels`, `--location`, `--odb-network`, `--properties-additional-ecpu-count-per-node`, `--properties-cluster-name`, `--properties-hostname-prefix`, `--properties-license-model`, `--properties-node-count`, `--properties-scan-listener-port-tcp`, `--properties-shape-attribute`, `--properties-ssh-public-keys`, `--request-id`, `--time-zone-id`, `--time-zone-version` (+1 more: `--help`)

### `delete`  ⚠️ write

Delete an ExadbVmCluster.

```bash
gcloud oracle-database exadb-vm-clusters delete EXADB_VM_CLUSTER
gcloud oracle-database exadb-vm-clusters delete my-instance --location=us-east4
```

- `--location`: The location id of the exadbVmCluster resource. To set the `location`…

Flags: `--async`, `--request-id`

### `describe`

Get details of a ExadbVmCluster.

```bash
gcloud oracle-database exadb-vm-clusters describe EXADB_VM_CLUSTER
gcloud oracle-database exadb-vm-clusters describe my-instance --location=us-east4
```

- `--location`: The location id of the exadbVmCluster resource. To set the `location`…

### `disable-identity-connector`  ⚠️ write

Disable the Workload Identity Connector for an Exadb VM Cluster.

```bash
gcloud oracle-database exadb-vm-clusters disable-identity-connector EXADB_VM_CLUSTER
gcloud oracle-database exadb-vm-clusters disable-identity-connector my-cluster --location=us-east4
```

- `--location`: The location id of the exadbVmCluster resource. To set the `location`…

Flags: `--async`

### `enable-identity-connector`  ⚠️ write

Enable the Workload Identity Connector for an Exadb VM Cluster.

```bash
gcloud oracle-database exadb-vm-clusters enable-identity-connector EXADB_VM_CLUSTER
gcloud oracle-database exadb-vm-clusters enable-identity-connector my-cluster --location=us-east4
```

- `--location`: The location id of the exadbVmCluster resource. To set the `location`…

Flags: `--async`

### `list`

List all ExadbVmClusters.

```bash
gcloud oracle-database exadb-vm-clusters list --location
gcloud oracle-database exadb-vm-clusters list --location=us-east4
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `remove-virtual-machine`  ⚠️ write

Remove virtual machines from an ExadbVmCluster.

```bash
gcloud oracle-database exadb-vm-clusters remove-virtual-machine EXADB_VM_CLUSTER --hostnames
gcloud oracle-database exadb-vm-clusters remove-virtual-machine my-instance --location=us-east4 --hostnames=host1,host2
```

- `--hostnames`: The list of host names of db nodes to be removed from the ExadbVmCluster.
- `--location`: The location id of the exadbVmCluster resource. To set the `location`…

Flags: `--async`, `--request-id`

### `update`  ⚠️ write

Update an ExadbVmCluster.

```bash
gcloud oracle-database exadb-vm-clusters update EXADB_VM_CLUSTER
gcloud oracle-database exadb-vm-clusters update my-instance --location=us-east4 --properties-node-count=4
```

- `--location`: The location id of the exadbVmCluster resource. To set the `location`…
- `--properties-node-count`: The number of nodes/VMs in the ExadbVmCluster.

Flags: `--async`, `--labels`, `--request-id` (+4 more: `--help`)
