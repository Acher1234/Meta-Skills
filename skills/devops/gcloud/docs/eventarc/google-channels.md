# `gcloud eventarc google-channels`

Manage Eventarc Google channels. Back to [index](index.md).

### `describe`

Describe an Eventarc Google channel.

```bash
gcloud eventarc google-channels describe
gcloud eventarc google-channels describe  --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

### `update`  ⚠️ write

Update an Eventarc Google channel.

```bash
gcloud eventarc google-channels update
gcloud eventarc google-channels update --location=us-central1
gcloud eventarc google-channels update --location=us-central1 --crypto-key=projects/PROJECT_ID/locations/KMS_LOCATION/keyRings/KEYRING/cryptoKeys/KEY
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--crypto-key`: Fully qualified name of the crypto key to use for customer-managed encryption.…

Flags:  (+4 more: `--help`)
