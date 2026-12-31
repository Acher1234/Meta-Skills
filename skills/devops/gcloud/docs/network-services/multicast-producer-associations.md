# `gcloud network-services multicast-producer-associations`

Manage Network Services MulticastProducerAssociations. Back to [index](index.md).

### `create`  ⚠️ write

Create a multicast producer association.

```bash
gcloud network-services multicast-producer-associations create MULTICAST_PRODUCER_ASSOCIATION --multicast-domain-activation --network
gcloud network-services multicast-producer-associations create my-multicast-producer-association --multicast-domain-activation=path-to-mda --network=path-to-network --location=zone
```

- `--multicast-domain-activation`: The multicast domain activation to be used.
- `--network`: The path of the multicast producer VPC network.
- `--location`: The location Id. To set the `location` attribute: * provide the argument…

Flags: `--async`, `--description`, `--labels`

### `delete`  ⚠️ write

Delete a multicast producer association.

```bash
gcloud network-services multicast-producer-associations delete MULTICAST_PRODUCER_ASSOCIATION
gcloud network-services multicast-producer-associations delete my-multicast-producer-association --location=zone
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

Flags: `--async`

### `describe`

Describe a multicast producer associations.

```bash
gcloud network-services multicast-producer-associations describe MULTICAST_PRODUCER_ASSOCIATION
gcloud network-services multicast-producer-associations describe my-multicast-producer-association --location=zone
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

### `list`

List multicast producer associations.

```bash
gcloud network-services multicast-producer-associations list --location
gcloud network-services multicast-producer-associations list --location=zone
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a multicast producer association.

```bash
gcloud network-services multicast-producer-associations update MULTICAST_PRODUCER_ASSOCIATION
gcloud network-services multicast-producer-associations update my-multicast-producer-association --description="new description" --location=zone
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--description`: The description for the multicast producer association.

Flags: `--async` (+3 more: `--help`)
