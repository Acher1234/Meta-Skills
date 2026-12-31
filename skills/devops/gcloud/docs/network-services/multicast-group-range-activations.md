# `gcloud network-services multicast-group-range-activations`

Manage Network Services MulticastGroupRangeActivations. Back to [index](index.md).

### `create`  ⚠️ write

Create a multicast group range activation.

```bash
gcloud network-services multicast-group-range-activations create MULTICAST_GROUP_RANGE_ACTIVATION --multicast-domain-activation --multicast-group-range
gcloud network-services multicast-group-range-activations create my-mg-range-activation --multicast-group-range=path-to-mgr --multicast-domain-activation=path-to-mda --location=zone
```

- `--multicast-group-range`: The multicast group range to be used.
- `--multicast-domain-activation`: The multicast domain activation to be used.
- `--location`: The location Id. To set the `location` attribute: * provide the argument…

Flags: `--async`, `--description`, `--enable-logging`, `--labels`

### `delete`  ⚠️ write

Delete a multicast group range activation.

```bash
gcloud network-services multicast-group-range-activations delete MULTICAST_GROUP_RANGE_ACTIVATION
gcloud network-services multicast-group-range-activations delete my-mg-range-activation --location=zone
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

Flags: `--async`

### `describe`

Describe a multicast group range activations.

```bash
gcloud network-services multicast-group-range-activations describe MULTICAST_GROUP_RANGE_ACTIVATION
gcloud network-services multicast-group-range-activations describe my-mg-range-activation --location=zone
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

### `list`

List multicast group range activations.

```bash
gcloud network-services multicast-group-range-activations list --location
gcloud network-services multicast-group-range-activations list --location=zone
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a multicast group range activation.

```bash
gcloud network-services multicast-group-range-activations update MULTICAST_GROUP_RANGE_ACTIVATION
gcloud network-services multicast-group-range-activations update my-multicast-group-range-activation --enable-logging --location=zone
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--enable-logging`: Whether to enable logging for this multicast group range activation. Use…

Flags: `--async`, `--description` (+3 more: `--help`)
