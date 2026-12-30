# `gcloud netapp kms-configs`

Create and manage Cloud NetApp Volumes KMS Configs. Back to [index](index.md).

### `create`  ⚠️ write

Create a Cloud NetApp Volumes KMS Config.

```bash
gcloud netapp kms-configs create KMS_CONFIG --kms-key
gcloud netapp kms-configs create KMS_CONFIG --location=us-central1 --kms-location=northamerica-northeast1 --kms-project=kms-project1 --kms-keyring=kms-keyring21 --kms-key=crypto-key1
```

- `--kms-key`: ID of the kms_key or fully qualified identifier for the kms_key. To set the…
- `--location`: The location of the kms_config. To set the `location` attribute: * provide the…
- `--kms-location`: The Cloud location for the kms_key. To set the `kms-location` attribute: *…
- `--kms-project`: The Cloud project for the kms_key. To set the `kms-project` attribute: *…
- `--kms-keyring`: The KMS keyring of the kms_key To set the `kms-keyring` attribute: * provide…

Flags: `--async`, `--description`, `--labels`

### `delete`  ⚠️ write

Delete a Cloud NetApp Volumes KMS Config.

```bash
gcloud netapp kms-configs delete KMS_CONFIG
gcloud netapp kms-configs delete KMS_CONFIG
gcloud netapp kms-configs delete KMS_CONFIG --async
```

- `--location`: The location of the kms_config. To set the `location` attribute: * provide the…
- `--async`: Return immediately, without waiting for the operation in progress to complete.

### `describe`

Show metadata for a Cloud NetApp Volumes KMS Config.

```bash
gcloud netapp kms-configs describe KMS_CONFIG
gcloud netapp kms-configs describe KMS_CONFIG
gcloud netapp kms-configs describe KMS_CONFIG --location=us-central1s
```

- `--location`: The location of the kms_config. To set the `location` attribute: * provide the…

### `encrypt`  ⚠️ write

Encrypt all existing volumes and storage pools in the same region with the desired Cloud NetApp Volumes KMS Config.

```bash
gcloud netapp kms-configs encrypt KMS_CONFIG
gcloud netapp kms-configs encrypt KMS_CONFIG --location=us-central1
```

- `--location`: The location of the kms_config. To set the `location` attribute: * provide the…

Flags: `--async`

### `list`

List Cloud NetApp Volumes KMS Configs.

```bash
gcloud netapp kms-configs list
gcloud netapp kms-configs list
gcloud netapp kms-configs list --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a Cloud NetApp Volumes KMS Config.

```bash
gcloud netapp kms-configs update KMS_CONFIG
gcloud netapp kms-configs update KMS_CONFIG --location=us-central1 --kms-location=europe-southwest1 --kms-project=new-kms-project --kms-keyring=kms-keyring2 --kms-key=crypto-key2
gcloud netapp kms-configs update KMS_CONFIG --async --location=us-central1 --kms-location=europe-southwest1 --kms-project=new-kms-project --kms-keyring=kms-keyring2 --kms-key=crypto-key2
```

- `--location`: The location of the kms_config. To set the `location` attribute: * provide the…
- `--kms-location`: The Cloud location for the kms_key. To set the `kms-location` attribute: *…
- `--kms-project`: The Cloud project for the kms_key. To set the `kms-project` attribute: *…
- `--kms-key`: ID of the kms_key or fully qualified identifier for the kms_key. To set the…
- `--kms-keyring`: The KMS keyring of the kms_key To set the `kms-keyring` attribute: * provide…

Flags: `--async`, `--description` (+3 more: `--help`)

### `verify`  ⚠️ write

Verify that the Cloud NetApp Volumes KMS Config is reachable.

```bash
gcloud netapp kms-configs verify KMS_CONFIG
gcloud netapp kms-configs verify KMS_CONFIG --location=us-central1
```

- `--location`: The location of the kms_config. To set the `location` attribute: * provide the…
