# `gcloud oracle-database goldengate-connections`

Manage Goldengate Connection resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a new GoldengateConnection.

```bash
gcloud oracle-database goldengate-connections create GOLDENGATE_CONNECTION --properties-connection-type --properties-display-name
gcloud oracle-database goldengate-connections create my-connection --location=us-east4 --display-name="my connection" \
```

- `--properties-connection-type`: The connection type. _PROPERTIES_CONNECTION_TYPE_ must be one of:…
- `--properties-display-name`: An object's Display Name.
- `--location`: For resources [goldengate-connection-properties-deployment-id,…

Flags: `--amazon-kinesis-connection-properties-access-key-id`, `--amazon-kinesis-connection-properties-aws-region`, `--amazon-kinesis-connection-properties-endpoint`, `--amazon-kinesis-connection-properties-secret-access-key`, `--amazon-kinesis-connection-properties-technology-type`, `--amazon-redshift-connection-properties-password`, `--amazon-redshift-connection-properties-password-secret-version`, `--amazon-redshift-connection-properties-technology-type`, `--amazon-redshift-connection-properties-url`, `--amazon-redshift-connection-properties-username`, `--amazon-s3-connection-properties-access-key-id`, `--amazon-s3-connection-properties-endpoint`, `--amazon-s3-connection-properties-region`, `--amazon-s3-connection-properties-secret-access-key`, `--amazon-s3-connection-properties-technology-type`, `--async`, `--azure-data-lake-storage-connection-properties-account`, `--azure-data-lake-storage-connection-properties-account-key-secret`, `--azure-data-lake-storage-connection-properties-authentication-type`, `--azure-data-lake-storage-connection-properties-authority-host` (+258 more: `--help`)

### `delete`  ⚠️ write

Delete a GoldengateConnection.

```bash
gcloud oracle-database goldengate-connections delete GOLDENGATE_CONNECTION
gcloud oracle-database goldengate-connections delete my-connection --location=us-east4
```

- `--location`: The location id of the goldengateConnection resource. To set the `location`…

Flags: `--async`, `--request-id`

### `describe`

Get details of a GoldengateConnection.

```bash
gcloud oracle-database goldengate-connections describe GOLDENGATE_CONNECTION
gcloud oracle-database goldengate-connections describe my-connection --location=us-east4
```

- `--location`: The location id of the goldengateConnection resource. To set the `location`…

### `list`

List all GoldengateConnections.

```bash
gcloud oracle-database goldengate-connections list --location
gcloud oracle-database goldengate-connections list --location=us-east4
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update labels of a GoldengateConnection.

```bash
gcloud oracle-database goldengate-connections update GOLDENGATE_CONNECTION
gcloud oracle-database goldengate-connections update my-connection --location=us-east4 --update-labels=env=prod,team=oasis
gcloud oracle-database goldengate-connections update my-connection --location=us-east4 --remove-labels=team
```

- `--location`: The location id of the goldengateConnection resource. To set the `location`…
- `--update-labels`: Update labels value or add key value pair. The labels or tags associated with…
- `--remove-labels`: Remove existing value from map labels. Sets `remove_labels` value. :::…

Flags: `--async`, `--labels`, `--request-id` (+1 more: `--help`)
