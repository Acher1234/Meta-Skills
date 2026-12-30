# `gcloud cluster-director clusters`

Deploy and manage large-scale AI and high-performance computing (HPC) clusters. Back to [index](index.md).

### `create`  ⚠️ write

Creates a Cluster Director resource.

```bash
gcloud cluster-director clusters create CLUSTER
gcloud cluster-director clusters create my-cluster --location=us-central1         --description="My cluster description"         --labels=env=prod,client=gcloud-cli         --create-network=name=network0         --create-filestores=name=locations/us-central1-a/instances/filestore0,tier=ZONAL,capacityGb={filestoreSize},fileshare={fileshare}         --filestores=locations/us-central1-a/instances/filestore1         --create-buckets=name=bucket0         --buckets=bucket1         --create-lustres=name=locations/us-central1-a/instances/lustre0,capacityGb={lustreSize},filesystem={filesystem}         --lustres=locations/us-central1-a/instances/lustre1         --reserved-instances=id=compute0,reservation=zones/us-central1-a/reservations/{reservation}         --slurm-login-node=machineType={machineType},zone=us-central1-a         --slurm-node-sets=id=nodeset0,computeId=compute0         --slurm-partitions=id=partition0,nodesetIds=[nodeset0]         --slurm-default-partition=partition0         --format=json
gcloud cluster-director clusters create my-cluster --location=us-central1 --reference-architecture=quickstart --create-network=name=network0
```

- `--location`: Location ID of the cluster resource. To set the `location` attribute: *…
- `--description`: Description of the cluster. For example --description "My cluster"
- `--labels`: Cluster labels as key value pairs. For example --labels…
- `--create-network`: Parameters to create a VPC (Virtual Private Cloud) network. Required fields: -…
- `--create-filestores`: Parameters to create a filestore instance. Required fields: - id - name - tier…

Flags: `--async`, `--buckets`, `--create-buckets`, `--create-lustres`, `--filestores`, `--flex-start-instances`, `--lustres`, `--network`, `--network-project`, `--on-demand-instances`, `--reference-architecture`, `--reserved-instances`, `--slurm-default-partition`, `--slurm-epilog-scripts`, `--slurm-login-node`, `--slurm-node-sets`, `--slurm-partitions`, `--slurm-prolog-scripts`, `--spot-instances`, `--subnet`

### `delete`  ⚠️ write

Deletes a Cluster Director resource.

```bash
gcloud cluster-director clusters delete CLUSTER
gcloud cluster-director clusters delete my-cluster --location=us-central1-a
```

- `--location`: Location ID of the cluster resource. To set the `location` attribute: *…

Flags: `--async`

### `describe`

Gets details of a Cluster Director resource.

```bash
gcloud cluster-director clusters describe CLUSTER
gcloud cluster-director clusters describe my-cluster --location=us-central1-a
```

- `--location`: Location ID of the cluster resource. To set the `location` attribute: *…

### `export`

Exports a Cluster Director resource.

```bash
gcloud cluster-director clusters export CLUSTER
gcloud cluster-director clusters export my-cluster --location=us-central1 --destination=cluster-config.yaml
```

- `--location`: Location ID of the cluster resource. To set the `location` attribute: *…
- `--destination`: Path to a YAML file where the configuration will be exported. The exported…

Flags: `--endpoint-mode`

### `import`  ⚠️ write

Imports a Cluster Director resource.

```bash
gcloud cluster-director clusters import CLUSTER
gcloud cluster-director clusters import my-cluster --location=us-central1 --source=cluster-config.yaml
```

- `--location`: Location ID of the cluster resource. To set the `location` attribute: *…
- `--source`: Path to a YAML file containing the configuration export data. The YAML file…

Flags: `--async`, `--endpoint-mode`

### `list`

List Cluster Director resources.

```bash
gcloud cluster-director clusters list --location
gcloud cluster-director clusters list --location=us-central1-a
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Updates a Cluster Director resource.

```bash
gcloud cluster-director clusters update CLUSTER
gcloud cluster-director clusters update my-cluster --location=us-central1-a         --description="My updated cluster description"         --add-labels=env=prod,client=gcloud-cli         --add-on-demand-instances=id=compute1,zone=us-central1-a,machineType=n2-standard-2         --add-reserved-instances=id=compute2,reservation=zones/us-central1-a/reservations/{reservation}         --add-spot-instances=id=compute3,zone=us-central1-a,machineType=n2-standard-2         --add-flex-start-instances=id=compute4,zone=us-central1-a,machineType=a4-highgpu-8g,maxDuration=10000s         --add-new-lustre-instances=lustre=locations/us-central1-a/instances/lustre1,capacityGb=1024,filesystem=lustre1         --add-lustre-instances=locations/us-central1-a/instances/lustre0         --add-slurm-node-sets=id=nodeset1,computeId=compute1         --add-slurm-node-sets=id=nodeset2,computeId=compute2         --add-slurm-node-sets=id=nodeset3,computeId=compute3         --add-slurm-node-sets=id=nodeset4,computeId=compute4         --add-slurm-partitions=id=partition1,nodesetIds=[nodeset1]         --add-slurm-partitions=id=partition2,nodesetIds=[nodeset2,nodeset3,nodeset4]         --slurm-default-partition=partition1
gcloud cluster-director clusters update my-cluster --location=us-central1-a         --update-slurm-node-sets=id=nodeset1,staticNodeCount=2,maxDynamicNodeCount=10         --update-slurm-partitions=id=partition1,nodesetIds=[nodeset0]
```

- `--location`: Location ID of the cluster resource. To set the `location` attribute: *…
- `--description`: Description of the cluster. For example --description "My cluster"
- `--add-labels`: Cluster labels as key value pairs. For example --add-labels…
- `--add-on-demand-instances`: Parameters to define cluster on demand instances. For example…
- `--add-reserved-instances`: Parameters to define cluster reserved instances. For example…

Flags: `--async`, `--slurm-default-partition` (+27 more: `--help`)
