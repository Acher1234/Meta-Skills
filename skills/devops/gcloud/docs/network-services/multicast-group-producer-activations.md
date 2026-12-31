# `gcloud network-services multicast-group-producer-activations`

Manage Network Services MulticastGroupProducerActivations. Back to [index](index.md).

### `create`  ⚠️ write

Create a multicast group producer activation.

```bash
gcloud network-services multicast-group-producer-activations create MULTICAST_GROUP_PRODUCER_ACTIVATION --multicast-producer-association
```

- `--multicast-producer-association`: The multicast producer association to be used.
- `--location`: The location Id. To set the `location` attribute: * provide the argument…

Flags: `--async`, `--description`, `--labels`, `--multicast-group-range-activation`

### `delete`  ⚠️ write

Delete a multicast group producer activation.

```bash
gcloud network-services multicast-group-producer-activations delete MULTICAST_GROUP_PRODUCER_ACTIVATION
gcloud network-services multicast-group-producer-activations delete my-multicast-group-producer-activation --location=zone
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

Flags: `--async`

### `describe`

Describe a multicast group producer activation.

```bash
gcloud network-services multicast-group-producer-activations describe MULTICAST_GROUP_PRODUCER_ACTIVATION
gcloud network-services multicast-group-producer-activations describe my-multicast-group-producer-activation --location=zone
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

### `list`

List multicast group producer activations.

```bash
gcloud network-services multicast-group-producer-activations list --location
gcloud network-services multicast-group-producer-activations list --location=zone
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a multicast group producer activation.

```bash
gcloud network-services multicast-group-producer-activations update MULTICAST_GROUP_PRODUCER_ACTIVATION
gcloud network-services multicast-group-producer-activations update my-mgpa --description="new description" --location=zone
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--description`: The description for the multicast group producer activation.

Flags: `--async` (+3 more: `--help`)
