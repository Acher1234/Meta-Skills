# `gcloud artifacts docker tags`

Manage Artifact Registry container image tags. Back to [index](index.md).

### `add`  ⚠️ write

Add a tag to a container image in Artifact Registry.

```bash
gcloud artifacts docker tags add DOCKER_IMAGE DOCKER_TAG
gcloud artifacts docker tags add us-west1-docker.pkg.dev/my-project/my-repository/busy-box@sha256:abcxyz us-west1-docker.pkg.dev/my-project/my-repository/busy-box:my-tag
gcloud artifacts docker tags add us-west1-docker.pkg.dev/my-project/my-repository/busy-box:latest us-west1-docker.pkg.dev/my-project/my-repository/busy-box:my-tag
```

### `delete`  ⚠️ write

Delete a tag from a container image in Artifact Registry.

```bash
gcloud artifacts docker tags delete DOCKER_TAG
gcloud artifacts docker tags delete us-west1-docker.pkg.dev/my-project/my-repository/busy-box:my-tag
```

### `list`

List all tags associated with a container image in Artifact Registry.

```bash
gcloud artifacts docker tags list [IMAGE_PATH]
gcloud artifacts docker tags list
gcloud artifacts docker tags list us-west1-docker.pkg.dev/my-project/my-repository
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`
