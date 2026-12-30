# `gcloud kms keys versions`

Create and manage versions. Back to [index](index.md).

### `create`  ⚠️ write

Create a new version.

```bash
gcloud kms keys versions create
```

- `--location`: Location of the keyring.

Flags: `--ekm-connection-key-path`, `--external-key-uri`, `--key`, `--keyring`, `--primary`

### `delete`  ⚠️ write

Delete a key version.

```bash
gcloud kms keys versions delete VERSION
```

- `--location`: Location of the keyring.

Flags: `--key`, `--keyring`

### `describe`

Get metadata for a given version.

```bash
gcloud kms keys versions describe VERSION
```

- `--location`: Location of the keyring.

Flags: `--attestation-file`, `--key`, `--keyring`

### `destroy`  ⚠️ write

Schedule a version to be destroyed.

```bash
gcloud kms keys versions destroy VERSION
```

- `--location`: Location of the keyring.

Flags: `--key`, `--keyring`

### `disable`  ⚠️ write

Disable a given version.

```bash
gcloud kms keys versions disable VERSION
```

- `--location`: Location of the keyring.

Flags: `--key`, `--keyring`

### `enable`  ⚠️ write

Enable a given version.

```bash
gcloud kms keys versions enable VERSION
```

- `--location`: Location of the keyring.

Flags: `--key`, `--keyring`

### `export-trusted-key-wrapped`

Export a trusted key wrapped CryptoKeyVersion.

```bash
gcloud kms keys versions export-trusted-key-wrapped VERSION --wrapping-key-version
```

- `--wrapping-key-version`: The resource name of the CryptoKeyVersion to use as a wrapping key.
- `--location`: Location of the keyring.

Flags: `--key`, `--keyring`, `--wrapped-key-file`

### `get-certificate-chain`

Get a certificate chain for a given version.

```bash
gcloud kms keys versions get-certificate-chain VERSION
gcloud kms keys versions get-certificate-chain 2 --key=frodo --keyring=fellowship --location=us-east1 --certificate-chain-type=cavium --output-file=/tmp/my/cavium.pem
```

- `--location`: Location of the keyring.
- `--key`: The containing key.
- `--keyring`: Key ring of the key.
- `--certificate-chain-type`: Certificate chain to retrieve. _CERTIFICATE_CHAIN_TYPE_ must be one of: *all*,…
- `--output-file`: Path to the output file to store PEM.

### `get-public-key`

Get the public key for a given version.

```bash
gcloud kms keys versions get-public-key VERSION
```

- `--location`: Location of the keyring.

Flags: `--key`, `--keyring`, `--output-file`, `--public-key-format`

### `import`  ⚠️ write

Import a version into an existing crypto key.

```bash
gcloud kms keys versions import --algorithm --import-job
```

- `--algorithm`: The algorithm to assign to the new key version. For more information about…
- `--import-job`: Name of the import job to import from.
- `--location`: Location of the keyring.

Flags: `--hsm-trusted-wrapping`, `--key`, `--keyring`, `--public-key-file`, `--target-key-file`, `--version`, `--wrapped-key-file`

### `import-trusted-key-wrapped`  ⚠️ write

Import a trusted key wrapped CryptoKeyVersion.

```bash
gcloud kms keys versions import-trusted-key-wrapped --algorithm --importing-key-version
```

- `--algorithm`: The algorithm to assign to the new key version. For more information about…
- `--importing-key-version`: The resource name of the CryptoKeyVersion to use as an importing key.
- `--location`: Location of the keyring.

Flags: `--key`, `--keyring`, `--version`, `--wrapped-key-file`

### `list`

List the versions within a key.

```bash
gcloud kms keys versions list
```

- `--location`: Location of the keyring.

Flags: `--filter`, `--key`, `--keyring`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `restore`  ⚠️ write

Restore a version scheduled for destruction.

```bash
gcloud kms keys versions restore VERSION
```

- `--location`: Location of the keyring.

Flags: `--key`, `--keyring`

### `update`  ⚠️ write

Update a key version.

```bash
gcloud kms keys versions update VERSION
```

- `--location`: Location of the keyring.

Flags: `--ekm-connection-key-path`, `--external-key-uri`, `--key`, `--keyring`, `--state`
