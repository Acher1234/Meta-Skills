# `gcloud network-connectivity multicloud-data-transfer-configs destinations`

Manage Destination resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a destination.

```bash
gcloud network-connectivity multicloud-data-transfer-configs destinations create DESTINATION --endpoints --ip-prefix
gcloud network-connectivity multicloud-data-transfer-configs destinations create destination-1 \
```

- `--endpoints`: Required, The list of `DestinationEndpoint` resources configured for the IP…
- `--ip-prefix`: The IP prefix that represents your workload on another CSP.
- `--location`: The location id of the destination resource. To set the `location` attribute:…

Flags: `--async`, `--description`, `--etag`, `--labels`, `--multicloud-data-transfer-config`, `--request-id`

### `delete`  ⚠️ write

Delete a destination.

```bash
gcloud network-connectivity multicloud-data-transfer-configs destinations delete DESTINATION
gcloud network-connectivity multicloud-data-transfer-configs destinations delete destination-1 \
```

- `--location`: The location id of the destination resource. To set the `location` attribute:…

Flags: `--async`, `--etag`, `--multicloud-data-transfer-config`, `--request-id`

### `describe`

Describe a destination.

```bash
gcloud network-connectivity multicloud-data-transfer-configs destinations describe DESTINATION
gcloud network-connectivity multicloud-data-transfer-configs destinations describe destination-1 \
```

- `--location`: The location id of the destination resource. To set the `location` attribute:…

Flags: `--multicloud-data-transfer-config`

### `list`

List destinations.

```bash
gcloud network-connectivity multicloud-data-transfer-configs destinations list --multicloud-data-transfer-config
gcloud network-connectivity multicloud-data-transfer-configs destinations list --multicloud-data-transfer-config=config-1 \
```

- `--multicloud-data-transfer-config`: ID of the multicloudDataTransferConfig or fully qualified identifier for the…
- `--location`: The location id of the multicloudDataTransferConfig resource. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--return-partial-success`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a destination.

```bash
gcloud network-connectivity multicloud-data-transfer-configs destinations update DESTINATION
gcloud network-connectivity multicloud-data-transfer-configs destinations update destination-1 \
```

- `--location`: The location id of the destination resource. To set the `location` attribute:…

Flags: `--async`, `--description`, `--endpoints`, `--etag`, `--labels`, `--multicloud-data-transfer-config`, `--request-id` (+6 more: `--help`)
