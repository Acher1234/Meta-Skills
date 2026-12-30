# `gcloud tasks cmek-config`

Get or change CMEK configuration for Cloud Tasks. Back to [index](index.md).

### `describe`

Get CMEK configuration for Cloud Tasks in the specified location.

```bash
gcloud tasks cmek-config describe --location
gcloud tasks cmek-config describe --location=my-location
```

- `--location`: Google Cloud location for the KMS key.

### `update`  ⚠️ write

Enable, disable, or edit CMEK configuration for Cloud Tasks in the specified location.

```bash
gcloud tasks cmek-config update
gcloud tasks cmek-config update --kms-key-name=projects/my-project/locations/my-location/keyRings/my-keyring/cryptoKeys/key
```

- `--location`: Google Cloud location for the KMS key.
- `--kms-key-name`: Fully qualified identifier for the key or just the key ID. The latter requires…

Flags: `--kms-keyring`, `--kms-project` (+1 more: `--help`)
