# `gcloud dataplex encryption-config`

Manage Dataplex encryption configs. Back to [index](index.md).

### `create`  ⚠️ write

Create a Dataplex encryption config resource.

```bash
gcloud dataplex encryption-config create ENCRYPTION_CONFIG
gcloud dataplex encryption-config create default --location=us-central1 --organization=test-org-id --key='test-key'
```

- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…
- `--organization`: The name of encryption config to use. To set the `organization` attribute: *…
- `--key`: The KMS key to use for encryption.

### `describe`

Describe an EncryptionConfig.

```bash
gcloud dataplex encryption-config describe ENCRYPTION_CONFIG
gcloud dataplex encryption-config describe default --location=us-central1 --organization=test-org
```

- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…
- `--organization`: Name of the Cloud organization to use. To set the `organization` attribute: *…

### `update`  ⚠️ write

Update an Encryption Config.

```bash
gcloud dataplex encryption-config update ENCRYPTION_CONFIG
gcloud dataplex encryption-config update organizations/ORGANIZATION_ID/locations/us-central1/encryptionConfigs/default --enable-metastore-encryption
```

- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…
- `--enable-metastore-encryption`: Helps user to explicitly enable cmek encryption for dataplex metadata storage.

Flags: `--organization`
