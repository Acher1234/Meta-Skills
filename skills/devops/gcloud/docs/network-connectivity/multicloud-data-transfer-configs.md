# `gcloud network-connectivity multicloud-data-transfer-configs`

Manage Multicloud Data Transfer Config resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a multicloudDataTransferConfig.

```bash
gcloud network-connectivity multicloud-data-transfer-configs create MULTICLOUD_DATA_TRANSFER_CONFIG
gcloud network-connectivity multicloud-data-transfer-configs create config-1 \
```

- `--location`: The location id of the multicloudDataTransferConfig resource. To set the…

Flags: `--async`, `--description`, `--etag`, `--labels`, `--request-id`, `--services`

### `delete`  ⚠️ write

Delete a multicloudDataTransferConfig.

```bash
gcloud network-connectivity multicloud-data-transfer-configs delete MULTICLOUD_DATA_TRANSFER_CONFIG
gcloud network-connectivity multicloud-data-transfer-configs delete config-1 \
```

- `--location`: The location id of the multicloudDataTransferConfig resource. To set the…

Flags: `--async`, `--etag`, `--request-id`

### `describe`

Describe a multicloudDataTransferConfig.

```bash
gcloud network-connectivity multicloud-data-transfer-configs describe MULTICLOUD_DATA_TRANSFER_CONFIG
gcloud network-connectivity multicloud-data-transfer-configs describe config-1 \
```

- `--location`: The location id of the multicloudDataTransferConfig resource. To set the…

### `list`

List multicloudDataTransferConfigs.

```bash
gcloud network-connectivity multicloud-data-transfer-configs list --location
gcloud network-connectivity multicloud-data-transfer-configs list --location=europe-west1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--return-partial-success`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a multicloudDataTransferConfig.

```bash
gcloud network-connectivity multicloud-data-transfer-configs update MULTICLOUD_DATA_TRANSFER_CONFIG
gcloud network-connectivity multicloud-data-transfer-configs update config-1 \
```

- `--location`: The location id of the multicloudDataTransferConfig resource. To set the…

Flags: `--async`, `--description`, `--etag`, `--labels`, `--request-id`, `--services` (+6 more: `--help`)
