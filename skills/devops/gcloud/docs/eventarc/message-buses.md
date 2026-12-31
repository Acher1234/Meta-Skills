# `gcloud eventarc message-buses`

Manage Eventarc message buses. Back to [index](index.md).

### `create`  ⚠️ write

Create an Eventarc message bus.

```bash
gcloud eventarc message-buses create MESSAGE_BUS
gcloud eventarc message-buses create my-message-bus --location=us-central1
```

- `--location`: The location for the Eventarc message bus, which should be one of the…

Flags: `--async`, `--crypto-key`, `--labels`, `--logging-config`

### `delete`  ⚠️ write

Delete an Eventarc message bus.

```bash
gcloud eventarc message-buses delete MESSAGE_BUS
gcloud eventarc message-buses delete my-message-bus --location=us-central1
```

- `--location`: The location for the Eventarc message bus, which should be one of the…

Flags: `--async`

### `describe`

Describe an Eventarc message bus.

```bash
gcloud eventarc message-buses describe MESSAGE_BUS
gcloud eventarc message-buses describe my-message-bus --location=us-central1
```

- `--location`: The location for the Eventarc message bus, which should be one of the…

### `list`

List Eventarc message buses.

```bash
gcloud eventarc message-buses list
gcloud eventarc message-buses list --location=us-central1
gcloud eventarc message-buses list --location=-
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `list-enrollments`

List Eventarc enrollments attached to an Eventarc message bus.

```bash
gcloud eventarc message-buses list-enrollments MESSAGE_BUS
gcloud eventarc message-buses list-enrollments my-message-bus --location=us-central1
```

- `--location`: The location for the Eventarc message bus, which should be one of the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `publish`  ⚠️ write

Publish to an Eventarc message bus.

```bash
gcloud eventarc message-buses publish MESSAGE_BUS (--avro-message \| --json-message)
gcloud eventarc message-buses publish my-message-bus --location=us-central1 --event-id=1234 --event-type=event-provider.event.v1.eventType --event-source="//event-provider/event/source" --event-data='{"key": "value"}' --event-attributes=attribute1=value
gcloud eventarc message-buses publish my-message-bus --location=us-central1 --json-message='{"id": 1234, "type": "event-provider.event.v1.eventType", "source": "//event-provider/event/source", "specversion": "1.0", "data": {"key": "value"}}'
```

- `--avro-message`: Base64-encoded Avro message to publish to the message bus.
- `--json-message`: JSON message to publish to the message bus.
- `--location`: The location for the Eventarc message bus, which should be one of the…
- `--event-id`: ID of the published event.
- `--event-type`: Event type of the published event.

Flags: `--event-attributes`, `--event-data`, `--event-source`

### `update`  ⚠️ write

Update an Eventarc message bus.

```bash
gcloud eventarc message-buses update MESSAGE_BUS
gcloud eventarc message-buses update my-message-bus --location=us-central1
gcloud eventarc message-buses update my-message-bus --location=us-central1 --crypto-key=projects/PROJECT_ID/locations/KMS_LOCATION/keyRings/KEYRING/cryptoKeys/KEY
```

- `--location`: The location for the Eventarc message bus, which should be one of the…
- `--crypto-key`: Fully qualified name of the crypto key to use for customer-managed encryption.…

Flags: `--async`, `--logging-config` (+4 more: `--help`)
