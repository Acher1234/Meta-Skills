# `gcloud managed-kafka connect-clusters`

Administer Managed Service for Apache Kafka connect-clusters. Back to [index](index.md).

### `create`  ⚠️ write

Create a Managed Service for Apache Kafka connect cluster.

```bash
gcloud managed-kafka connect-clusters create CONNECT_CLUSTER --cpu --kafka-cluster --memory --primary-subnet
gcloud managed-kafka connect-clusters create myconnectorCluster --location=us-central1 --cpu=3 --memory=3GiB --primary-subnet=projects/PROJECT_ID/regions/us-central1/subnetworks/default --kafka-cluster=my-kafka-cluster OR --kafka-cluster=projects/PROJECT_ID/locations/us-central1/clusters/my-kafka-cluster
```

- `--cpu`: The number of vCPUs to provision for the cluster. The minimum is 3.
- `--memory`: The memory to provision for the cluster in bytes. The value must be between 1…
- `--primary-subnet`: VPC subnet to make available to the Kafka Connect cluster. Structured like:…
- `--kafka-cluster`: The resource path of the Kafka cluster to connect to, or the name of the Kafka…
- `--location`: ID of the location of the Managed Service for Apache Kafka resource. See…

Flags: `--additional-subnet`, `--async`, `--config-file`, `--configs`, `--dns-name`, `--labels`, `--secret`

### `delete`  ⚠️ write

Delete a Managed Service for Apache Kafka connect cluster.

```bash
gcloud managed-kafka connect-clusters delete CONNECT_CLUSTER
gcloud managed-kafka connect-clusters delete myconnectcluster --location=us-central1
```

- `--location`: ID of the location of the Managed Service for Apache Kafka resource. See…

Flags: `--async`

### `describe`

Describe a Managed Service for Apache Kafka connect cluster.

```bash
gcloud managed-kafka connect-clusters describe CONNECT_CLUSTER
gcloud managed-kafka connect-clusters describe myconnectcluster --location=us-central1
```

- `--location`: ID of the location of the Managed Service for Apache Kafka resource. See…

### `list`

List all Managed Service for Apache Kafka connect clusters in a given location.

```bash
gcloud managed-kafka connect-clusters list --location
gcloud managed-kafka connect-clusters list --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `update`  ⚠️ write

Update a Managed Service for Apache Kafka for BigQuery connect cluster.

```bash
gcloud managed-kafka connect-clusters update CONNECT_CLUSTER
gcloud managed-kafka connect-clusters update myconnectorCluster --location=us-central1 --configs=KEY1=VALUE1,KEY2=VALUE2... OR --config-file=my-config-file.yaml --cpu=3 --memory=3GiB --primary-subnet=projects/my-project/regions/us-central1/subnetworks/default/1 --dns-name=bootstrap.myconnectorCluster.us-central1.managedkafka.my-project.cloud.goog:9092 --secret=projects/my-project/secrets/my-secret/versions/1 --labels=KEY1=VALUE1,KEY2=VALUE2...
```

- `--location`: ID of the location of the Managed Service for Apache Kafka resource. See…
- `--configs`: Configuration for the connect cluster that are overridden from the cluster…
- `--config-file`: The path to the JSON or YAML file containing the configuration that are…
- `--cpu`: The number of vCPUs to provision for the cluster. The minimum is 3.
- `--memory`: The memory to provision for the cluster in bytes. The value must be between 1…

Flags: `--additional-subnet`, `--async`, `--dns-name`, `--labels`, `--primary-subnet`, `--secret` (+4 more: `--help`)
