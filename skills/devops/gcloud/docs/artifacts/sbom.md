# `gcloud artifacts sbom`

Manage Artifact SBOMs. Back to [index](index.md).

### `export`

Export SBOM files to Google Cloud Storage.

```bash
gcloud artifacts sbom export --uri
gcloud artifacts sbom export --uri=us-west1-docker.pkg.dev/my-project/my-repository/busy-box@sha256:abcxyz
```

- `--uri`: The URI of the Artifact Registry image the SBOM is exported for. A 'gcr.io'…
- `--location`: If specified, all requests to Artifact Analysis for occurrences will go to…

### `list`

List SBOM file references.

```bash
gcloud artifacts sbom list
gcloud artifacts sbom list
gcloud artifacts sbom list --resource="us-east1-docker.pkg.dev/project/repo/my-image:1.0"
```

- `--location`: If specified, all requests to Artifact Analysis for occurrences will go to…
- `--resource`: List SBOM file references related to the image resource uri.

Flags: `--dependency`, `--filter`, `--limit`, `--page-size`, `--resource-prefix`, `--sort-by`

### `load`  ⚠️ write

Upload an SBOM file and create a reference occurrence.

```bash
gcloud artifacts sbom load --source --uri
gcloud artifacts sbom load --source=/path/to/sbom.json               --uri=us-west1-docker.pkg.dev/my-project/my-repository/busy-box@sha256:abcxyz
gcloud artifacts sbom load --source=/path/to/sbom.json               --uri=us-west1-docker.pkg.dev/my-project/my-repository/busy-box@sha256:abcxyz               --kms-key-version=projects/my-project/locations/us-west1/keyRings/my-key-ring/cryptoKeys/my-key/cryptoKeyVersions/1
```

- `--source`: The SBOM file for uploading.
- `--uri`: The URI of the artifact the SBOM is generated from. The URI can be a Docker…
- `--location`: If specified, all requests to Artifact Analysis for occurrences will go to…
- `--kms-key-version`: Cloud KMS key version to sign the SBOM reference. The key version provided…

Flags: `--destination`
