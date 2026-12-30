# `gcloud pubsub lite-subscriptions`

Manage Pub/Sub Lite subscriptions. Back to [index](index.md).

### `ack-up-to`  ⚠️ write

Acknowledge messages on a Pub/Sub Lite subscription.

```bash
gcloud pubsub lite-subscriptions ack-up-to SUBSCRIPTION --offset --partition
gcloud pubsub lite-subscriptions ack-up-to mysubscription --location=us-central1-a --partition=0 --offset=10
```

- `--partition`: The topic partition. Partitions are zero indexed, so the partition must be in…
- `--offset`: The offset of a message within a topic partition. Must be greater than or…
- `--location`: ID of the location of the Pub/Sub Lite resource. To set the `location`…

### `create`  ⚠️ write

Create a Pub/Sub Lite subscription.

```bash
gcloud pubsub lite-subscriptions create SUBSCRIPTION --topic
gcloud pubsub lite-subscriptions create mysubscription --location=us-central1-a --topic=mytopic
gcloud pubsub lite-subscriptions create mysubscription --location=us-central1-a --topic=mytopic --starting-offset=beginning
```

- `--topic`: Topic ID associated with the subscription.
- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--starting-offset`: The offset at which a newly created or seeked subscription starts receiving…

Flags: `--delivery-requirement`, `--event-time`, `--export-dead-letter-topic`, `--export-desired-state`, `--export-pubsub-topic`, `--publish-time`

### `delete`  ⚠️ write

Delete a Pub/Sub Lite subscription.

```bash
gcloud pubsub lite-subscriptions delete SUBSCRIPTION
gcloud pubsub lite-subscriptions delete mysubscription --location=us-central1-a
```

- `--location`: ID of the location of the Pub/Sub Lite resource. To set the `location`…

### `describe`

Describe a Pub/Sub Lite subscription.

```bash
gcloud pubsub lite-subscriptions describe SUBSCRIPTION
gcloud pubsub lite-subscriptions describe mysubscription --location=us-central1-a
```

- `--location`: ID of the location of the Pub/Sub Lite resource. To set the `location`…

### `list`

List Pub/Sub Lite subscriptions.

```bash
gcloud pubsub lite-subscriptions list
gcloud pubsub lite-subscriptions list --location=us-central1-a --limit=5
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--limit`: Maximum number of resources to list. The default is *unlimited*. This flag…

Flags: `--filter`, `--page-size`, `--sort-by`

### `seek`  ⚠️ write

Seek a Pub/Sub Lite subscription.

```bash
gcloud pubsub lite-subscriptions seek SUBSCRIPTION (--event-time \| --publish-time \| --starting-offset)
gcloud pubsub lite-subscriptions seek mysubscription --location=us-central1-a --starting-offset=beginning
gcloud pubsub lite-subscriptions seek mysubscription --location=us-central1-a --publish-time="2021-01-01T12:00:00Z" --async
```

- `--event-time`: The event time to which you seek a subscription. The subscription seeks to the…
- `--starting-offset`: The offset at which a newly created or seeked subscription starts receiving…
- `--publish-time`: The publish time to which you seek a subscription. Messages with publish time…
- `--location`: ID of the location of the Pub/Sub Lite resource. To set the `location`…
- `--async`: Return immediately, without waiting for the operation in progress to complete.

### `subscribe`  ⚠️ write

Stream messages from a Pub/Sub Lite subscription.

```bash
gcloud pubsub lite-subscriptions subscribe SUBSCRIPTION
gcloud pubsub lite-subscriptions subscribe mysubscription --location=us-central1-a --auto-ack
gcloud pubsub lite-subscriptions subscribe mysubscription --location=us-central1-a --partitions=0,1,2
```

- `--location`: ID of the location of the Pub/Sub Lite resource. To set the `location`…
- `--auto-ack`: Automatically ACK every message received on this subscription.
- `--partitions`: The partitions this subscriber should connect to to receive messages. If…

Flags: `--num-messages`

### `update`  ⚠️ write

Update a Pub/Sub Lite subscription.

```bash
gcloud pubsub lite-subscriptions update SUBSCRIPTION
gcloud pubsub lite-subscriptions update mysubscription --location=us-central1-a --delivery-requirement=DELIVER_IMMEDIATELY
```

- `--location`: ID of the location of the Pub/Sub Lite resource. To set the `location`…
- `--delivery-requirement`: When this subscription should send messages to subscribers relative to…

Flags: `--export-dead-letter-topic`, `--export-desired-state`, `--export-pubsub-topic`
