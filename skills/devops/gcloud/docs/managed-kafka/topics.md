# `gcloud managed-kafka topics`

Administer Managed Service for Apache Kafka topics. Back to [index](index.md).

### `create`  ⚠️ write

Create a Managed Service for Apache Kafka topic.

```bash
gcloud managed-kafka topics create TOPIC --partitions --replication-factor
gcloud managed-kafka topics create mytopic --cluster=mycluster --location=us-central1 --partitions=1 --replication-factor=3
```

- `--partitions`: The number of partitions in a topic. You can increase the partition count for…
- `--replication-factor`: The number of replicas of each partition. A replication factor of 3 is…
- `--location`: ID of the location of the Managed Service for Apache Kafka resource. See…
- `--cluster`: The cluster name. To set the `cluster` attribute: * provide the argument…

Flags: `--configs`

### `delete`  ⚠️ write

Delete a Managed Service for Apache Kafka topic.

```bash
gcloud managed-kafka topics delete TOPIC
gcloud managed-kafka topics delete mytopic --cluster=mycluster --location=us-central1
```

- `--location`: ID of the location of the Managed Service for Apache Kafka resource. See…
- `--cluster`: The cluster name. To set the `cluster` attribute: * provide the argument…

### `describe`

Describe a Managed Service for Apache Kafka topic.

```bash
gcloud managed-kafka topics describe TOPIC
gcloud managed-kafka topics describe mytopic --cluster=mycluster --location=us-central1
```

- `--location`: ID of the location of the Managed Service for Apache Kafka resource. See…
- `--cluster`: The cluster name. To set the `cluster` attribute: * provide the argument…

### `list`

List all Managed Service for Apache Kafka topics in a given cluster.

```bash
gcloud managed-kafka topics list CLUSTER
gcloud managed-kafka topics list mycluster --location=us-central1
```

- `--location`: ID of the location of the Managed Service for Apache Kafka resource. See…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `update`  ⚠️ write

Update a Managed Service for Apache Kafka topic.

```bash
gcloud managed-kafka topics update TOPIC
gcloud managed-kafka topics update mytopic --cluster=mycluster --location=us-central1 --partitions=3
```

- `--location`: ID of the location of the Managed Service for Apache Kafka resource. See…
- `--cluster`: The cluster name. To set the `cluster` attribute: * provide the argument…
- `--partitions`: The number of partitions in a topic. You can increase the partition count for…

Flags: `--configs` (+1 more: `--help`)
