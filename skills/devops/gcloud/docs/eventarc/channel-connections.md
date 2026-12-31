# `gcloud eventarc channel-connections`

Manage Eventarc channel connections. Back to [index](index.md).

### `create`  ⚠️ write

Create an Eventarc channel connection.

```bash
gcloud eventarc channel-connections create CHANNEL_CONNECTION --activation-token --channel
gcloud eventarc channel-connections create my-channel-connection --channel=my-channel --activation-token=channel-activation-token
```

- `--channel`: Subscriber channel for which to create the channel connection. This argument…
- `--activation-token`: Activation token for the specified channel.
- `--location`: The location for the Eventarc channel connection, which should be either…

Flags: `--async`, `--labels`

### `delete`  ⚠️ write

Delete an Eventarc channel connection.

```bash
gcloud eventarc channel-connections delete CHANNEL_CONNECTION
gcloud eventarc channel-connections delete my-channel-connection --location=us-central1
```

- `--location`: The location for the Eventarc channel connection, which should be either…

Flags: `--async`

### `describe`

Describe an Eventarc channel connection.

```bash
gcloud eventarc channel-connections describe CHANNEL_CONNECTION
gcloud eventarc channel-connections describe my-channel-connection --location=us-central1
```

- `--location`: The location for the Eventarc channel connection, which should be either…

### `list`

List Eventarc channel connections.

```bash
gcloud eventarc channel-connections list
gcloud eventarc channel-connections list --location=us-central1
gcloud eventarc channel-connections list --location=-
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
