# `gcloud network-services multicast-group-consumer-activations`

Manage Network Services MulticastGroupConsumerActivations. Back to [index](index.md).

### `create`  ⚠️ write

Create a multicast group consumer activation.

```bash
gcloud network-services multicast-group-consumer-activations create MULTICAST_GROUP_CONSUMER_ACTIVATION --multicast-consumer-association
```

- `--multicast-consumer-association`: The multicast consumer association to be used.
- `--location`: The location Id. To set the `location` attribute: * provide the argument…

Flags: `--async`, `--description`, `--enable-logging`, `--labels`, `--multicast-group-range-activation`

### `delete`  ⚠️ write

Delete a multicast group consumer activation.

```bash
gcloud network-services multicast-group-consumer-activations delete MULTICAST_GROUP_CONSUMER_ACTIVATION
gcloud network-services multicast-group-consumer-activations delete my-multicast-group-consumer-activation --location=zone
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

Flags: `--async`

### `describe`

Describe a multicast group consumer activation.

```bash
gcloud network-services multicast-group-consumer-activations describe MULTICAST_GROUP_CONSUMER_ACTIVATION
gcloud network-services multicast-group-consumer-activations describe my-multicast-group-consumer-activation --location=zone
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

### `list`

List multicast group consumer activations.

```bash
gcloud network-services multicast-group-consumer-activations list --location
gcloud network-services multicast-group-consumer-activations list --location=zone
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a multicast group consumer activation.

```bash
gcloud network-services multicast-group-consumer-activations update MULTICAST_GROUP_CONSUMER_ACTIVATION
gcloud network-services multicast-group-consumer-activations update my-multicast-group-consumer-activation --enable-logging --location=zone
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--enable-logging`: Whether to enable logging for this multicast group consumer activation. Use…

Flags: `--async`, `--description` (+3 more: `--help`)
