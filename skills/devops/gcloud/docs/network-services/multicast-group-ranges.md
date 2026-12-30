# `gcloud network-services multicast-group-ranges`

Manage Network Services MulticastGroupRanges. Back to [index](index.md).

### `create`  ⚠️ write

Create a multicast group range.

```bash
gcloud network-services multicast-group-ranges create MULTICAST_GROUP_RANGE --multicast-domain --reserved-internal-range
gcloud network-services multicast-group-ranges create my-multicast-group-range --reserved-internal-range=path-to-ir  --multicast-domain=path-to-md --location=global
```

- `--reserved-internal-range`: The reserved internal range to be used.
- `--multicast-domain`: The multicast domain to be used.
- `--location`: The location Id. To set the `location` attribute: * provide the argument…

Flags: `--async`, `--consumer-accept-list`, `--description`, `--distribution-scope`, `--enable-logging`, `--labels`, `--require-explicit-accept`

### `delete`  ⚠️ write

Delete a multicast group range.

```bash
gcloud network-services multicast-group-ranges delete MULTICAST_GROUP_RANGE
gcloud network-services multicast-group-ranges delete my-multicast-group-range --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

Flags: `--async`

### `describe`

Describe a multicast group range.

```bash
gcloud network-services multicast-group-ranges describe MULTICAST_GROUP_RANGE
gcloud network-services multicast-group-ranges describe my-multicast-group-range --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

### `list`

List multicast group ranges.

```bash
gcloud network-services multicast-group-ranges list --location
gcloud network-services multicast-group-ranges list --location=global
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a multicast group range.

```bash
gcloud network-services multicast-group-ranges update MULTICAST_GROUP_RANGE
gcloud network-services multicast-group-ranges update my-multicast-group-range --require-explicit-accept --enable-logging --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--require-explicit-accept`: Whether an empty consumer accept list will reject all consumer projects. Use…
- `--enable-logging`: Whether to enable logging for this multicast group range. Use…

Flags: `--async`, `--consumer-accept-list`, `--description` (+6 more: `--help`)
