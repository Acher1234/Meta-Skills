# `gcloud kms`

Manage cryptographic keys in the cloud. Back to [index](index.md).

### `asymmetric-decrypt`  ⚠️ write

Decrypt an input file using an asymmetric-encryption key version.

```bash
gcloud kms asymmetric-decrypt --ciphertext-file --plaintext-file
```

- `--ciphertext-file`: File path of the ciphertext file to decrypt.
- `--plaintext-file`: File path of the plaintext file to output.
- `--location`: Location of the keyring.

Flags: `--key`, `--keyring`, `--skip-integrity-verification`, `--version`

### `asymmetric-sign`  ⚠️ write

Sign a user input file using an asymmetric-signing key version.

```bash
gcloud kms asymmetric-sign --input-file --signature-file
```

- `--input-file`: Path to the input file to sign.
- `--signature-file`: Path to the signature file to output.
- `--location`: Location of the keyring.

Flags: `--digest-algorithm`, `--key`, `--keyring`, `--skip-integrity-verification`, `--version`

### `decapsulate`  ⚠️ write

Decapsulate an input file using a key-encapsulation key version.

```bash
gcloud kms decapsulate --ciphertext-file --shared-secret-file
```

- `--ciphertext-file`: File path of the ciphertext file to decapsulate.
- `--shared-secret-file`: File path of the shared secret file to output.
- `--location`: Location of the keyring.

Flags: `--key`, `--keyring`, `--skip-integrity-verification`, `--version`

### `decrypt`  ⚠️ write

Decrypt a ciphertext file using a Cloud KMS key.

```bash
gcloud kms decrypt --ciphertext-file --plaintext-file
```

- `--ciphertext-file`: File path of the ciphertext file to decrypt. This file should contain the…
- `--plaintext-file`: File path of the plaintext file to output.
- `--location`: Location of the keyring.

Flags: `--additional-authenticated-data-file`, `--key`, `--keyring`, `--skip-integrity-verification`

### `encrypt`  ⚠️ write

Encrypt a plaintext file using a key.

```bash
gcloud kms encrypt --ciphertext-file --plaintext-file
```

- `--ciphertext-file`: File path of the ciphertext file to output.
- `--plaintext-file`: File path of the plaintext file to encrypt.
- `--location`: Location of the keyring.

Flags: `--additional-authenticated-data-file`, `--key`, `--keyring`, `--skip-integrity-verification`, `--version`

### `mac-sign`  ⚠️ write

Sign a user input file using a MAC key version.

```bash
gcloud kms mac-sign --input-file --signature-file
```

- `--input-file`: Path to the input file to sign.
- `--signature-file`: Path to the signature file to output.
- `--location`: Location of the keyring.

Flags: `--key`, `--keyring`, `--skip-integrity-verification`, `--version`

### `mac-verify`  ⚠️ write

Verify a user signature file using a MAC key version.

```bash
gcloud kms mac-verify --input-file --signature-file
```

- `--input-file`: Path to the input file to use for verification.
- `--signature-file`: Path to the signature file to be verified.
- `--location`: Location of the keyring.

Flags: `--key`, `--keyring`, `--skip-integrity-verification`, `--version`

### `raw-decrypt`  ⚠️ write

Decrypt a ciphertext file using a raw key.

```bash
gcloud kms raw-decrypt --ciphertext-file --plaintext-file --version
```

- `--ciphertext-file`: File path of the ciphertext file to decrypt.
- `--plaintext-file`: File path of the plaintext file to store the decrypted data.
- `--version`: Version to use for decryption.
- `--location`: Location of the keyring.

Flags: `--additional-authenticated-data-file`, `--initialization-vector-file`, `--key`, `--keyring`, `--skip-integrity-verification`

### `raw-encrypt`  ⚠️ write

Encrypt a plaintext file using a raw key.

```bash
gcloud kms raw-encrypt --ciphertext-file --plaintext-file --version
```

- `--ciphertext-file`: File path of the ciphertext file to output.
- `--plaintext-file`: File path of the plaintext file to encrypt.
- `--version`: Version to use for encryption.
- `--location`: Location of the keyring.

Flags: `--additional-authenticated-data-file`, `--initialization-vector-file`, `--key`, `--keyring`, `--skip-integrity-verification`
