# `gcloud pubsub lite-topics`

Manage Pub/Sub Lite topics. Back to [index](index.md).

### `create`  ⚠️ write

Create a Pub/Sub Lite topic.

```bash
gcloud pubsub lite-topics create TOPIC --partitions --per-partition-bytes
gcloud pubsub lite-topics create mytopic --location=us-central1-a --partitions=1 --per-partition-bytes=30GiB --message-retention-period=2w
```

- `--partitions`: Number of partitions in the topic.
- `--per-partition-bytes`: Provisioned storage, in bytes, per partition. If the number of bytes stored in…
- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--message-retention-period`: How long a published message is retained. If unset, messages will only be…

Flags: `--per-partition-publish-mib`, `--per-partition-subscribe-mib`, `--throughput-reservation`

### `delete`  ⚠️ write

Delete a Pub/Sub Lite topic.

```bash
gcloud pubsub lite-topics delete TOPIC
gcloud pubsub lite-topics delete mytopic --location=us-central1-a
```

- `--location`: ID of the location of the Pub/Sub Lite resource. To set the `location`…

### `describe`

Describe a Pub/Sub Lite topic.

```bash
gcloud pubsub lite-topics describe TOPIC
gcloud pubsub lite-topics describe mytopic --location=us-central1-a
```

- `--location`: ID of the location of the Pub/Sub Lite resource. To set the `location`…

### `list`

List Pub/Sub Lite topics.

```bash
gcloud pubsub lite-topics list
gcloud pubsub lite-topics list --location=us-central1-a --limit=5
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--limit`: Maximum number of resources to list. The default is *unlimited*. This flag…

Flags: `--filter`, `--page-size`, `--sort-by`

### `list-subscriptions`

List Pub/Sub Lite subscriptions for a given Lite topic.

```bash
gcloud pubsub lite-topics list-subscriptions TOPIC
gcloud pubsub lite-topics list-subscriptions mytopic --location=us-central1-a
```

- `--location`: ID of the location of the Pub/Sub Lite resource. To set the `location`…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `publish`  ⚠️ write

Publish Pub/Sub Lite messages.

```bash
gcloud pubsub lite-topics publish TOPIC
gcloud pubsub lite-topics publish mytopic --location=us-central1-a --message="Hello World!"
gcloud pubsub lite-topics publish mytopic --location=us-central1-a --message="Hello World!" --ordering-key="key" --attributes=KEY1=VAL1,KEY2=VAL2
```

- `--location`: ID of the location of the Pub/Sub Lite resource. To set the `location`…
- `--message`: The body of the message to publish to the given topic name.
- `--ordering-key`: A string key, used for ordering delivery to subscribers. All messages with the…
- `--attributes`: Comma-separated list of attributes. Each ATTRIBUTE has the form name="value".…

Flags: `--event-time`

### `update`  ⚠️ write

Update a Pub/Sub Lite topic.

```bash
gcloud pubsub lite-topics update TOPIC
gcloud pubsub lite-topics update mytopic --location=us-central1-a --per-partition-publish-mib=10
```

- `--location`: ID of the location of the Pub/Sub Lite resource. To set the `location`…
- `--per-partition-publish-mib`: Topic partition publish throughput capacity in MiB/s. Must be between 4 and 16.

Flags: `--message-retention-period`, `--partitions`, `--per-partition-bytes`, `--per-partition-subscribe-mib`, `--throughput-reservation`
