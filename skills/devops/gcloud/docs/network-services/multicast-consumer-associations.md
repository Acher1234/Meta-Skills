# `gcloud network-services multicast-consumer-associations`

Manage Network Services MulticastConsumerAssociations. Back to [index](index.md).

### `create`  ⚠️ write

Create a multicast consumer association.

```bash
gcloud network-services multicast-consumer-associations create MULTICAST_CONSUMER_ASSOCIATION --multicast-domain-activation --network
gcloud network-services multicast-consumer-associations create my-multicast-consumer-association --multicast-domain-activation=path-to-mda --network=path-to-network --location=zone
```

- `--multicast-domain-activation`: The multicast domain activation to be used.
- `--network`: The path of the multicast consumer VPC network.
- `--location`: The location Id. To set the `location` attribute: * provide the argument…

Flags: `--async`, `--description`, `--labels`

### `delete`  ⚠️ write

Delete a multicast consumer association.

```bash
gcloud network-services multicast-consumer-associations delete MULTICAST_CONSUMER_ASSOCIATION
gcloud network-services multicast-consumer-associations delete my-multicast-consumer-association --location=zone
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

Flags: `--async`

### `describe`

Describe a multicast consumer association.

```bash
gcloud network-services multicast-consumer-associations describe MULTICAST_CONSUMER_ASSOCIATION
gcloud network-services multicast-consumer-associations describe my-multicast-consumer-association --location=zone
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

### `list`

List multicast consumer associations.

```bash
gcloud network-services multicast-consumer-associations list --location
gcloud network-services multicast-consumer-associations list --location=zone
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a multicast consumer association.

```bash
gcloud network-services multicast-consumer-associations update MULTICAST_CONSUMER_ASSOCIATION
gcloud network-services multicast-consumer-associations update my-multicast-consumer-association --description="new description" --location=zone
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--description`: The description for the multicast consumer association.

Flags: `--async` (+3 more: `--help`)
