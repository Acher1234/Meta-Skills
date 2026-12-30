# `gcloud artifacts docker images`

Manage Artifact Registry container images. Back to [index](index.md).

### `delete`  ⚠️ write

Delete an Artifact Registry container image.

```bash
gcloud artifacts docker images delete IMAGE
gcloud artifacts docker images delete us-west1-docker.pkg.dev/my-project/my-repository/busy-box
gcloud artifacts docker images delete us-west1-docker.pkg.dev/my-project/my-repository/busy-box@sha256:abcxyz
```

Flags: `--async`, `--delete-tags`

### `describe`

Describe an Artifact Registry container image.

```bash
gcloud artifacts docker images describe IMAGE
gcloud artifacts docker images describe us-west1-docker.pkg.dev/my-project/my-repository/busy-box@sha256:abcxyz
gcloud artifacts docker images describe us-west1-docker.pkg.dev/my-project/my-repository/busy-box:my-tag
```

Flags: `--metadata-filter`, `--show-all-metadata`, `--show-build-details`, `--show-deployment`, `--show-image-basis`, `--show-package-vulnerability`, `--show-provenance`, `--show-sbom-references`

### `get-operation`

Get an On-Demand Scanning operation.

```bash
gcloud artifacts docker images get-operation OPERATION
gcloud artifacts docker images get-operation projects/my-project/locations/europe/operations/ddf40882-0d55-4214-a619-c1c36df5040c
```

- `--location`: Cloud multi-region. To set the `location` attribute: * provide the argument…

### `list`

List Artifact Registry container images.

```bash
gcloud artifacts docker images list [IMAGE_PATH]
gcloud artifacts docker images list
gcloud artifacts docker images list --include-tags
```

- `--include-tags`: If specified, tags associated with each image digest are displayed up to a…

Flags: `--filter`, `--limit`, `--occurrence-filter`, `--page-size`, `--show-occurrences`, `--show-occurrences-from`, `--sort-by`

### `list-vulnerabilities`

List On-Demand Scanning vulnerabilities.

```bash
gcloud artifacts docker images list-vulnerabilities SCAN
gcloud artifacts docker images list-vulnerabilities projects/my-project/locations/europe/scans/fff66882-0z55-4333-l619-z1z00df6040c
```

- `--location`: Cloud multi-region. To set the `location` attribute: * provide the argument…

Flags: `--limit`, `--page-size`

### `scan`  ⚠️ write

Perform a vulnerability scan on a container image.

```bash
gcloud artifacts docker images scan RESOURCE_URI
gcloud artifacts docker images scan us-west1-docker.pkg.dev/my-project/my-repository/busy-box@sha256:abcxyz --remote
gcloud artifacts docker images scan eu.gcr.io/my-project/my-repository/my-image:latest --remote --location=europe
```

- `--location`: The API location in which to perform package analysis. Consider choosing a…
- `--remote`: Whether the container image is located remotely or on your local machine.

Flags: `--additional-package-types`, `--async`, `--skip-package-types`
