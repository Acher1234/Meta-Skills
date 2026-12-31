# `gcloud managed-kafka connectors`

Administer Managed Service for Apache Kafka connectors. Back to [index](index.md).

### `create`  ⚠️ write

Create a Managed Service for Apache Kafka connector.

```bash
gcloud managed-kafka connectors create CONNECTOR (--config-file \| --configs)
gcloud managed-kafka connectors create myconnector --location=us-central1 --connect-cluster=mycluster --configs=connector.class="com.google.pubsub.kafka.source.CloudPubSubSourceConnector",cps.subscription="my-subscription",... [--task-restart-min-backoff=60s] [--task-restart-max-backoff=30m] [--task-retry-disabled=true]
gcloud managed-kafka connectors create myconnector --location=us-central1 --connect-cluster=mycluster --config-file=my-config-file.yaml [--task-restart-min-backoff=60s] [--task-restart-max-backoff=30m] [--task-retry-disabled=true]
```

- `--configs`: Configuration for the connector that are overridden from the connector…
- `--config-file`: The path to the JSON or YAML file containing the configuration that are…
- `--location`: ID of the location of the Managed Service for Apache Kafka resource. See…
- `--connect-cluster`: The connect cluster name. To set the `connect-cluster` attribute: * provide…
- `--task-restart-min-backoff`: The minimum amount of time to wait before retrying a failed task in seconds.…

Flags: `--task-restart-max-backoff`, `--task-retry-disabled`

### `delete`  ⚠️ write

Delete a Managed Service for Apache Kafka connector.

```bash
gcloud managed-kafka connectors delete CONNECTOR
gcloud managed-kafka connectors delete myconnector --location=us-central1 --connect-cluster=mycluster
```

- `--location`: ID of the location of the Managed Service for Apache Kafka resource. See…
- `--connect-cluster`: The connect cluster name. To set the `connect-cluster` attribute: * provide…

### `describe`

Describe a Managed Service for Apache Kafka connector.

```bash
gcloud managed-kafka connectors describe CONNECTOR
gcloud managed-kafka connectors describe myconnector --location=us-central1 --connect-cluster=mycluster
```

- `--location`: ID of the location of the Managed Service for Apache Kafka resource. See…
- `--connect-cluster`: The connect cluster name. To set the `connect-cluster` attribute: * provide…

### `list`

List all Managed Service for Apache Kafka connectors for a given connect cluster.

```bash
gcloud managed-kafka connectors list CONNECT_CLUSTER
gcloud managed-kafka connectors list mycluster --location=us-central1
```

- `--location`: ID of the location of the Managed Service for Apache Kafka resource. See…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `pause`  ⚠️ write

Pauses operation of a Managed Service for Apache Kafka connector.

```bash
gcloud managed-kafka connectors pause CONNECTOR
gcloud managed-kafka connectors pause myconnector --location=us-central1 --connect-cluster=mycluster
```

- `--location`: ID of the location of the Managed Service for Apache Kafka resource. See…
- `--connect-cluster`: The connect cluster name. To set the `connect-cluster` attribute: * provide…

### `restart`  ⚠️ write

Restarts a Managed Service for Apache Kafka connector.

```bash
gcloud managed-kafka connectors restart CONNECTOR
gcloud managed-kafka connectors restart myconnector --location=us-central1 --connect-cluster=mycluster
```

- `--location`: ID of the location of the Managed Service for Apache Kafka resource. See…
- `--connect-cluster`: The connect cluster name. To set the `connect-cluster` attribute: * provide…

### `resume`  ⚠️ write

Resumes operation of a stopped Managed Service for Apache Kafka connector.

```bash
gcloud managed-kafka connectors resume CONNECTOR
gcloud managed-kafka connectors resume myconnector --location=us-central1 --connect-cluster=mycluster
```

- `--location`: ID of the location of the Managed Service for Apache Kafka resource. See…
- `--connect-cluster`: The connect cluster name. To set the `connect-cluster` attribute: * provide…

### `stop`  ⚠️ write

Stops operation of a Managed Service for Apache Kafka connector.

```bash
gcloud managed-kafka connectors stop CONNECTOR
gcloud managed-kafka connectors stop myconnector --location=us-central1 --connect-cluster=mycluster
```

- `--location`: ID of the location of the Managed Service for Apache Kafka resource. See…
- `--connect-cluster`: The connect cluster name. To set the `connect-cluster` attribute: * provide…

### `update`  ⚠️ write

Update a Managed Service for Apache Kafka connector.

```bash
gcloud managed-kafka connectors update CONNECTOR
gcloud managed-kafka connectors update myconnector --location=us-central1 --configs=KEY1=VALUE1,KEY2=VALUE2... --connect-cluster=mycluster [--task-restart-min-backoff=60s] [--task-restart-max-backoff=30m] [--task-retry-disabled=true]
gcloud managed-kafka connectors update myconnector --location=us-central1 --config-file=my-config-file.yaml --connect-cluster=mycluster [--task-restart-min-backoff=60s] [--task-restart-max-backoff=30m] [--task-retry-disabled=true]
```

- `--location`: ID of the location of the Managed Service for Apache Kafka resource. See…
- `--configs`: Configuration for the connector that are overridden from the connector…
- `--connect-cluster`: The connect cluster name. To set the `connect-cluster` attribute: * provide…
- `--task-restart-min-backoff`: The minimum amount of time to wait before retrying a failed task in seconds.…
- `--task-restart-max-backoff`: The maximum amount of time to wait before retrying a failed task in seconds.…

Flags: `--config-file`, `--task-retry-disabled`
