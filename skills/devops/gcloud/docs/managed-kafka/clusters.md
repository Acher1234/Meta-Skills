# `gcloud managed-kafka clusters`

Administer Managed Service for Apache Kafka clusters. Back to [index](index.md).

### `create`  ⚠️ write

Create a Managed Service for Apache Kafka cluster.

```bash
gcloud managed-kafka clusters create CLUSTER --cpu --memory --subnets
gcloud managed-kafka clusters create mycluster --location=us-central1 --cpu=3 --memory=3GiB --subnets=projects/PROJECT_ID/regions/us-central1/subnetworks/default
```

- `--cpu`: The number of vCPUs to provision for the cluster. The minimum is 3.
- `--memory`: The memory to provision for the cluster in bytes. The value must be between 1…
- `--subnets`: A comma-separated list of VPC subnets from which the cluster is accessible.…
- `--location`: ID of the location of the Managed Service for Apache Kafka resource. See…

Flags: `--allowed-source-ip-ranges`, `--async`, `--auto-rebalance`, `--broker-disk`, `--encryption-key`, `--labels`, `--mtls-ca-pools`, `--public-cluster`, `--ssl-principal-mapping-rules`

### `delete`  ⚠️ write

Delete a Managed Service for Apache Kafka cluster.

```bash
gcloud managed-kafka clusters delete CLUSTER
gcloud managed-kafka clusters delete mycluster --location=us-central1
```

- `--location`: ID of the location of the Managed Service for Apache Kafka resource. See…

Flags: `--async`

### `describe`

Describe a Managed Service for Apache Kafka cluster.

```bash
gcloud managed-kafka clusters describe CLUSTER
gcloud managed-kafka clusters describe mycluster --location=us-central1
```

- `--location`: ID of the location of the Managed Service for Apache Kafka resource. See…

Flags: `--full`

### `list`

List all Managed Service for Apache Kafka clusters in a given location.

```bash
gcloud managed-kafka clusters list --location
gcloud managed-kafka clusters list --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `update`  ⚠️ write

Update a Managed Service for Apache Kafka cluster.

```bash
gcloud managed-kafka clusters update CLUSTER
gcloud managed-kafka clusters update mycluster --location=us-central1 --cpu=3
```

- `--location`: ID of the location of the Managed Service for Apache Kafka resource. See…
- `--cpu`: The number of vCPUs to provision for the cluster. The minimum is 3.

Flags: `--allow-broker-downscale-on-cluster-upscale`, `--allowed-source-ip-ranges`, `--async`, `--auto-rebalance`, `--broker-disk`, `--labels`, `--memory`, `--mtls-ca-pools`, `--public-cluster`, `--ssl-principal-mapping-rules`, `--subnets` (+1 more: `--help`)
