# `gcloud scheduler cmek-config`

Manage CMEK configuration for Cloud Scheduler. Back to [index](index.md).

### `describe`

Get CMEK configuration for Cloud Scheduler in the specified location.

```bash
gcloud scheduler cmek-config describe --location
gcloud scheduler cmek-config describe --location=my-location
```

- `--location`: Google Cloud location for the KMS key.

### `update`  ⚠️ write

Update CMEK configuration for Cloud Scheduler in the specified location.

```bash
gcloud scheduler cmek-config update
gcloud scheduler cmek-config update --location=my-location --kms-project=new-kms-project --kms-keyring=kms-keyring2 --kms-key-name=crypto-key2
```

- `--location`: Google Cloud location for the KMS key.
- `--kms-project`: Google Cloud project for the KMS key.
- `--kms-keyring`: KMS keyring of the KMS key.
- `--kms-key-name`: Fully qualified identifier for the key or just the key ID. The latter requires…

Flags:  (+1 more: `--help`)
