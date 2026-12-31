# `gcloud container binauthz attestations`

Create and manage Google Binary Authorization attestations. Back to [index](index.md).

### `create`  ⚠️ write

Create a Binary Authorization attestation.

```bash
gcloud container binauthz attestations create --artifact-url --public-key-id --signature-file
```

- `--artifact-url`: Container URL. May be in the `gcr.io/repository/image` format, or may…
- `--public-key-id`: The ID of the public key that will be used to verify the signature of the…
- `--signature-file`: Path to file containing the signature to store, or `-` to read signature from…

Flags: `--attestor`, `--attestor-project`, `--note`, `--note-project`, `--payload-file`, `--validate`

### `list`

List Binary Authorization attestations.

```bash
gcloud container binauthz attestations list
```

Flags: `--artifact-url`, `--attestor`, `--attestor-project`, `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
