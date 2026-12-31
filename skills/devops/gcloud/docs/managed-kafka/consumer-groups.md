# `gcloud managed-kafka consumer-groups`

Administer Managed Service for Apache Kafka consumer groups. Back to [index](index.md).

### `delete`  ⚠️ write

Delete a Managed Service for Apache Kafka consumer group.

```bash
gcloud managed-kafka consumer-groups delete CONSUMER_GROUP
gcloud managed-kafka consumer-groups delete myconsumergroup --cluster=mycluster --location=us-central1
```

- `--location`: ID of the location of the Managed Service for Apache Kafka resource. See…
- `--cluster`: The cluster name. To set the `cluster` attribute: * provide the argument…

### `describe`

Describe a Managed Service for Apache Kafka consumer group.

```bash
gcloud managed-kafka consumer-groups describe CONSUMER_GROUP
gcloud managed-kafka consumer-groups describe myconsumergroup --cluster=mycluster --location=us-central1
```

- `--location`: ID of the location of the Managed Service for Apache Kafka resource. See…
- `--cluster`: The cluster name. To set the `cluster` attribute: * provide the argument…

### `list`

List all Managed Service for Apache Kafka consumer groups in a given cluster and location.

```bash
gcloud managed-kafka consumer-groups list CLUSTER
gcloud managed-kafka consumer-groups list mycluster --location=us-central1
```

- `--location`: ID of the location of the Managed Service for Apache Kafka resource. See…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--view`

### `update`  ⚠️ write

Update a Managed Service for Apache Kafka consumer group.

```bash
gcloud managed-kafka consumer-groups update CONSUMER_GROUP --topics-file
```

- `--topics-file`: The path to the JSON or YAML file containing the configuration of the topics…
- `--location`: ID of the location of the Managed Service for Apache Kafka resource. See…

Flags: `--cluster`
