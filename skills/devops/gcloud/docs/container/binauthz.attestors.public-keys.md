# `gcloud container binauthz attestors public-keys`

Create and manage public keys associated with Attestation Authorities. Back to [index](index.md).

### `add`  ⚠️ write

Add a public key to an Attestor.

```bash
gcloud container binauthz attestors public-keys add --attestor
```

- `--attestor`: ID of the attestor or fully qualified identifier for the attestor. To set the…

Flags: `--comment`, `--keyversion`, `--keyversion-key`, `--keyversion-keyring`, `--keyversion-location`, `--keyversion-project`, `--pgp-public-key-file`, `--pkix-public-key-algorithm`, `--pkix-public-key-file`, `--public-key-id-override`

### `remove`  ⚠️ write

Remove a public key from an Attestor.

```bash
gcloud container binauthz attestors public-keys remove PUBLIC_KEY_ID --attestor
```

- `--attestor`: ID of the attestor or fully qualified identifier for the attestor. To set the…

### `update`  ⚠️ write

Update a public key on an Attestor.

```bash
gcloud container binauthz attestors public-keys update PUBLIC_KEY_ID --attestor
```

- `--attestor`: ID of the attestor or fully qualified identifier for the attestor. To set the…

Flags: `--comment`, `--pgp-public-key-file`
