# `gcloud eventarc channels`

Manage Eventarc channels. Back to [index](index.md).

### `create`  ⚠️ write

Create an Eventarc channel.

```bash
gcloud eventarc channels create CHANNEL
gcloud eventarc channels create my-channel --location=us-central1
gcloud eventarc channels create my-channel --location=us-central1 --crypto-key=projects/PROJECT_ID/locations/KMS_LOCATION/keyRings/KEYRING/cryptoKeys/KEY
```

- `--location`: The location for the Eventarc channel, which should be either `global` or one…
- `--crypto-key`: Fully qualified name of the crypto key to use for customer-managed encryption.…

Flags: `--async`, `--labels`, `--provider`

### `delete`  ⚠️ write

Delete an Eventarc channel.

```bash
gcloud eventarc channels delete CHANNEL
gcloud eventarc channels delete my-channel --location=us-central1
```

- `--location`: The location for the Eventarc channel, which should be either `global` or one…

Flags: `--async`

### `describe`

Describe an Eventarc channel.

```bash
gcloud eventarc channels describe CHANNEL
gcloud eventarc channels describe my-channel --location=us-central1
```

- `--location`: The location for the Eventarc channel, which should be either `global` or one…

### `list`

List Eventarc channels.

```bash
gcloud eventarc channels list
gcloud eventarc channels list --location=us-central1
gcloud eventarc channels list --location=-
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update an Eventarc channel.

```bash
gcloud eventarc channels update CHANNEL
gcloud eventarc channels update my-channel --location=us-central1
gcloud eventarc channels update my-channel --location=us-central1 --crypto-key=projects/PROJECT_ID/locations/KMS_LOCATION/keyRings/KEYRING/cryptoKeys/KEY
```

- `--location`: The location for the Eventarc channel, which should be either `global` or one…
- `--crypto-key`: Fully qualified name of the crypto key to use for customer-managed encryption.…

Flags: `--async` (+4 more: `--help`)
