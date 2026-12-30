# `gcloud artifacts image-streaming-cache`

Manage Artifact Registry image streaming caches. Back to [index](index.md).

### `create`  ⚠️ write

Initiates the prewarming of a specified artifact version or tag.

```bash
gcloud artifacts image-streaming-cache create [ARTIFACT] --stream-location
gcloud artifacts image-streaming-cache create projects/my-proj/locations/us-central1/repositories/my-repo/packages/my-pkg/versions/sha256:abc123 --stream-location=us-east1
gcloud artifacts image-streaming-cache create --package=my-pkg --tag=latest --location=us-central1 --repository=my-repo --stream-location=us-east1
```

- `--stream-location`: The target Cloud Region where the artifact should be prewarmed.
- `--location`: Location of the package. To set the `location` attribute: * provide the…
- `--package`: ID of the package or fully qualified identifier for the package. To set the…
- `--tag`: The tag name to prewarm (e.g., 'latest').
- `--repository`: Repository of the package. To set the `repository` attribute: * provide the…

Flags: `--force`, `--retention-days`, `--version`

### `delete`  ⚠️ write

Removes the prewarmed state of a specific artifact from a specific stream location.

```bash
gcloud artifacts image-streaming-cache delete [ARTIFACT] --stream-location
gcloud artifacts image-streaming-cache delete --package=my-pkg --tag=latest --repository=my-repo --location=us-central1 --stream-location=us-east1
gcloud artifacts image-streaming-cache delete projects/my-proj/locations/us-central1/repositories/my-repo/packages/my-pkg/versions/sha256:abc123 --stream-location=us-east1
```

- `--stream-location`: The target Cloud Region where the artifact should be prewarmed.
- `--location`: Location of the package. To set the `location` attribute: * provide the…
- `--package`: ID of the package or fully qualified identifier for the package. To set the…
- `--tag`: The tag to remove (e.g., 'latest').
- `--repository`: Repository of the package. To set the `repository` attribute: * provide the…

Flags: `--version`

### `describe`

Checks and describes the prewarmed status of an artifact.

```bash
gcloud artifacts image-streaming-cache describe [ARTIFACT] --stream-location
gcloud artifacts image-streaming-cache describe --package=my-pkg --tag=latest --repository=my-repo --location=us-central1 --stream-location=us-east1
gcloud artifacts image-streaming-cache describe projects/my-proj/locations/us-central1/repositories/my-repo/packages/my-pkg/versions/sha256:abc123 --stream-location=us-east1
```

- `--stream-location`: The target Cloud Region where the artifact should be prewarmed.
- `--location`: Location of the package. To set the `location` attribute: * provide the…
- `--package`: ID of the package or fully qualified identifier for the package. To set the…
- `--tag`: The tag to check (e.g., 'latest').
- `--repository`: Repository of the package. To set the `repository` attribute: * provide the…

Flags: `--version`

### `list`

Lists artifacts that are prewarmed within a given repository.

```bash
gcloud artifacts image-streaming-cache list
gcloud artifacts image-streaming-cache list --repository=my-repo --location=us-central1 --filter="stream_location=us-east1"
```

- `--location`: Location of the repository. To set the `location` attribute: * provide the…
- `--repository`: ID of the repository or fully qualified identifier for the repository. To set…
- `--filter`: Apply a Boolean filter _EXPRESSION_ to each resource item to be listed. If the…

Flags: `--limit`, `--page-size`
